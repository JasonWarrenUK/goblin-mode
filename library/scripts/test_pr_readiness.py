#!/usr/bin/env python3
"""Tests for pr-readiness.py. Run from this directory:
python3 -m unittest test_pr_readiness -v
"""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("pr_readiness", Path(__file__).resolve().parent / "pr-readiness.py")
readiness = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(readiness)


def run(result, at, name="build", workflow="CI"):
	done = result not in ("QUEUED", "IN_PROGRESS")
	return {"name": name, "workflowName": workflow, "startedAt": at, "status": "COMPLETED" if done else result,
			"conclusion": result if done else ""}


def review(login, state, at, commit, association="MEMBER"):
	return {"author": {"login": login}, "state": state, "submittedAt": at, "commit": {"oid": commit},
			"authorAssociation": association, "id": "R_" + login}


def pr(checks=(), reviews=(), decision="APPROVED"):
	return {"number": 1, "state": "OPEN", "mergeable": "MERGEABLE", "author": {"login": "author"},
			"reviewDecision": decision, "reviews": list(reviews), "statusCheckRollup": list(checks)}


class Checks(unittest.TestCase):
	def ready(self, *checks, **options):
		return readiness.judge(pr(checks), **options)["ready"]

	def test_newest_run_stands(self):
		self.assertTrue(self.ready(run("CANCELLED", "1"), run("SUCCESS", "2")))
		self.assertTrue(self.ready(run("SUCCESS", "2"), run("FAILURE", "1")))
		for bad in ("FAILURE", "CANCELLED", "IN_PROGRESS", "BRAND_NEW_VALUE"):
			self.assertFalse(self.ready(run("SUCCESS", "1"), run(bad, "2")), bad)

	def test_skip_is_invisible(self):
		self.assertFalse(self.ready(run("FAILURE", "1"), run("SKIPPED", "2")))
		self.assertFalse(self.ready(run("CANCELLED", "1"), run("SKIPPED", "2")))
		self.assertTrue(self.ready(run("FAILURE", "1"), run("SUCCESS", "2"), run("SKIPPED", "3")))
		self.assertTrue(self.ready(run("SKIPPED", "1")))
		self.assertFalse(self.ready(run("SKIPPED", "1"), require_checks=True))
		self.assertFalse(self.ready(require_checks=True))

	def test_same_job_in_two_workflows_is_two_checks(self):
		self.assertFalse(self.ready(run("FAILURE", "1", workflow="A"), run("SUCCESS", "2", workflow="B")))

	def test_tie_and_missing_start_block(self):
		self.assertFalse(self.ready(run("SUCCESS", "1"), run("FAILURE", "1")))
		for start in (None, readiness.ZERO_TIME):
			self.assertFalse(self.ready(run("QUEUED", start), run("SUCCESS", "2")))

	def test_status_context(self):
		old = {"context": "ci", "state": "FAILURE", "startedAt": "1"}
		self.assertTrue(self.ready(old, {"context": "ci", "state": "SUCCESS", "startedAt": "2"}))
		self.assertFalse(self.ready({"context": "ci", "state": "EXPECTED", "startedAt": "2"}))


class Reviews(unittest.TestCase):
	REQUEST = review("one", "CHANGES_REQUESTED", "1", "old")

	def judge(self, *reviews, **options):
		return readiness.judge(pr(reviews=reviews, decision="CHANGES_REQUESTED"), **options)

	def test_later_approval_by_another_supersedes(self):
		result = self.judge(self.REQUEST, review("two", "APPROVED", "2", "new"))
		self.assertTrue(result["ready"])
		self.assertEqual(result["superseded"][0]["reviewer"], "one")

	def test_blocks(self):
		cases = {
			"no approval": [],
			"approval before request": [review("two", "APPROVED", "0", "new")],
			"no new commits": [review("two", "APPROVED", "2", "old")],
			"own approval": [review("author", "APPROVED", "2", "new")],
			"outsider": [review("two", "APPROVED", "2", "new", "NONE")],
			"withdrawn": [review("two", "APPROVED", "2", "new"), review("two", "DISMISSED", "3", "new")],
			"re-requested": [review("two", "APPROVED", "2", "new"), review("one", "CHANGES_REQUESTED", "3", "new")],
			"second requester": [review("two", "APPROVED", "2", "new"), review("three", "CHANGES_REQUESTED", "3", "newer")],
		}
		for label, extra in cases.items():
			self.assertFalse(self.judge(self.REQUEST, *extra)["ready"], label)

	def test_comment_does_not_withdraw_anything(self):
		self.assertTrue(self.judge(self.REQUEST, review("two", "APPROVED", "2", "new"), review("one", "COMMENTED", "3", "new"))["ready"])

	def test_missing_decision_blocks_unless_solo(self):
		self.assertFalse(readiness.judge(pr(decision=""))["ready"])
		self.assertTrue(readiness.judge(pr(decision=""), solo=True)["ready"])


if __name__ == "__main__":
	unittest.main()
