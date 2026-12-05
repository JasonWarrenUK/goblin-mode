#!/usr/bin/env python3
"""Tests for gen-skills-index.py: skills switched off in settings.json.

Run from this directory: python3 -m unittest test_gen_skills_index -v
(or python3 -m pytest test_gen_skills_index.py). Needs PyYAML, as the script does.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "gen-skills-index.py"

spec = importlib.util.spec_from_file_location("gen_skills_index", SCRIPT)
gen_skills_index = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(gen_skills_index)


def write_skill(skills_dir: Path, name: str, flag: str) -> None:
	folder = skills_dir / name
	folder.mkdir(parents=True)
	(folder / "SKILL.md").write_text(
		"\n".join(["---", f"name: {name}", f"description: The {name} skill.", flag, "---", "", "# body", ""])
	)


class SwitchedOffNames(unittest.TestCase):
	def read(self, content: str | None) -> set[str]:
		with tempfile.TemporaryDirectory() as tmp:
			path = Path(tmp) / "settings.json"
			if content is not None:
				path.write_text(content)
			return gen_skills_index.read_switched_off(path)

	def test_only_off_counts(self) -> None:
		overrides = {"gamma": "off", "beta": "name-only", "alpha": "on", "delta": "user-invocable-only"}
		self.assertEqual(self.read(json.dumps({"skillOverrides": overrides})), {"gamma"})

	def test_missing_file_switches_nothing_off(self) -> None:
		self.assertEqual(self.read(None), set())

	def test_unparsable_file_switches_nothing_off(self) -> None:
		self.assertEqual(self.read("{ not json"), set())

	def test_no_overrides_key(self) -> None:
		self.assertEqual(self.read(json.dumps({"permissions": {}})), set())

	def test_overrides_of_the_wrong_shape(self) -> None:
		self.assertEqual(self.read(json.dumps({"skillOverrides": ["gamma"]})), set())


class GeneratedIndex(unittest.TestCase):
	def generate(self, settings: dict | None, rules: tuple[str, ...] = ()) -> tuple[str, str]:
		"""Run the script against a throwaway repository; return (index, root README)."""
		with tempfile.TemporaryDirectory() as tmp:
			root = Path(tmp)
			for rule in rules:
				(root / "rules").mkdir(exist_ok=True)
				(root / "rules" / rule).write_text("# rule\n")
			skills = root / "skills"
			write_skill(skills, "alpha", "disable-model-invocation: true")
			write_skill(skills, "beta", "user-invocable: false")
			write_skill(skills, "gamma", "user-invocable: false")
			readme = root / "README.md"
			readme.write_text(
				"\n".join(["# Repo", "", gen_skills_index.COUNTS_START, "stale", gen_skills_index.COUNTS_END, ""])
			)
			if settings is not None:
				(root / "settings.json").write_text(json.dumps(settings))
			paths = {
				"REPO_ROOT": root,
				"SETTINGS_PATH": root / "settings.json",
				"SKILLS_DIR": skills,
				"INDEX_PATH": skills / "README.md",
				"ROOT_README_PATH": readme,
				"AGENTS_DIR": root / "agents",
				"RULES_DIR": root / "rules",
				"GLOBAL_HOOKS_DIR": root / "hooks",
				"PROJECT_HOOKS_DIR": root / ".claude" / "hooks",
			}
			with contextlib.ExitStack() as stack:
				for name, value in paths.items():
					stack.enter_context(mock.patch.object(gen_skills_index, name, value))
				stack.enter_context(mock.patch("sys.argv", ["gen-skills-index.py"]))
				stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
				self.assertEqual(gen_skills_index.main(), 0)
			return (skills / "README.md").read_text(), readme.read_text()

	def test_switched_off_skill_leaves_the_tables_and_the_counts(self) -> None:
		index, readme = self.generate({"skillOverrides": {"gamma": "off"}})
		active, _, switched_off = index.partition("## Switched Off")
		self.assertIn("| `beta` |", active)
		self.assertNotIn("`gamma`", active)
		self.assertIn("| `gamma` | role | The gamma skill. |", switched_off)
		self.assertIn("| **Skills (role)**    | 1 |", readme)
		self.assertIn("| **Skills (command)** | 1 |", readme)
		self.assertIn("| **Skills (switched off)** | 1 |", readme)

	def test_other_override_values_stay_listed(self) -> None:
		index, readme = self.generate({"skillOverrides": {"gamma": "name-only"}})
		self.assertNotIn("## Switched Off", index)
		self.assertIn("| `gamma` |", index)
		self.assertIn("| **Skills (role)**    | 2 |", readme)

	def test_without_settings_every_skill_is_active(self) -> None:
		index, readme = self.generate(None)
		self.assertNotIn("## Switched Off", index)
		self.assertIn("| `gamma` |", index)
		self.assertIn("| **Skills (role)**    | 2 |", readme)
		self.assertNotIn("switched off", readme)
		self.assertNotIn("**Rules**", readme)

	def test_rules_are_counted_when_there_are_any(self) -> None:
		_, readme = self.generate(None, rules=("api-design.md", "testing.md"))
		self.assertIn("| **Rules**      | 2 |", readme)


if __name__ == "__main__":
	unittest.main()
