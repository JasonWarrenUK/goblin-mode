#!/usr/bin/env python3
"""pr-readiness.py: judge a pull request's checks and reviews, so pr-land reads
one verdict instead of reducing GitHub's check rollup by eye.

Checks. The rollup holds every run made for the head commit. Skipped runs are
dropped first: a skip tested nothing, so it neither passes nor clears a check.
Of the rest, the newest run by start time stands for each check. A check is its
workflow plus job name, or a status's context. An entry with no start time is
kept, and runs tied on start time all count. The rollup does not say which event
started a run, so two events running one job on one commit share a key.

Reviews. Each reviewer's latest verdict stands; a comment changes nothing. The
PR is approved when GitHub says so, or when every standing change request was
followed by new commits and then a standing approval from someone else
who is an owner, member or collaborator (GitHub enforces write access itself).

usage: pr-readiness.py [--solo] [--require-checks] <pr-number|pr-url>
  --solo            the project has no reviewers: do not require an approval
  --require-checks  no runs at all (or only skipped ones) blocks: use for a
                    stack layer and after a push
Prints JSON: ready, reasons, checks, review, superseded (change requests
overtaken by a later approval; GitHub may still need these dismissed).
exit codes: 0 ready, 1 not ready, 2 environment or usage error
"""
from __future__ import annotations

import json
import subprocess
import sys

FIELDS = "number,state,mergeable,mergeStateStatus,reviewDecision,reviews,author,statusCheckRollup"
PASSING = {"SUCCESS", "NEUTRAL"}
TRUSTED = {"OWNER", "MEMBER", "COLLABORATOR"}
ZERO_TIME = "0001-01-01T00:00:00Z"


def outcome(check: dict) -> str:
	"""SUCCESS, FAILURE and so on for a finished check, else its unfinished status."""
	if "context" in check:
		return str(check.get("state") or "UNKNOWN").upper()
	status = str(check.get("status") or "UNKNOWN").upper()
	return str(check.get("conclusion") or "UNKNOWN").upper() if status == "COMPLETED" else status


def check_key(check: dict) -> tuple:
	if "context" in check:
		return ("context", check["context"])
	return ("run", check.get("workflowName"), check.get("name"))


def check_label(check: dict) -> str:
	if "context" in check:
		return str(check["context"])
	return " / ".join(str(p) for p in (check.get("workflowName"), check.get("name")) if p)


def newest_runs(rollup: list[dict]) -> list[dict]:
	kept: list[dict] = []
	newest: dict[tuple, list[dict]] = {}
	for check in rollup:
		if outcome(check) == "SKIPPED":
			continue
		started = check.get("startedAt")
		if not started or started == ZERO_TIME:
			kept.append(check)
			continue
		key = check_key(check)
		current = newest.get(key)
		if current is None or started > current[0]["startedAt"]:
			newest[key] = [check]
		elif started == current[0]["startedAt"]:
			current.append(check)
	return kept + [check for group in newest.values() for check in group]


def passes(check: dict) -> bool:
	result = outcome(check)
	return result == "SUCCESS" if "context" in check else result in PASSING


def login_of(item: dict) -> str | None:
	return (item.get("author") or {}).get("login")


def commit_of(review: dict) -> str | None:
	return (review.get("commit") or {}).get("oid")


def standing_reviews(reviews: list[dict]) -> list[dict]:
	latest: dict[str | None, dict] = {}
	for review in sorted(reviews, key=lambda r: r.get("submittedAt") or ""):
		if review.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
			latest[login_of(review)] = review
	return list(latest.values())


def supersedes(approval: dict, request: dict, pr_author: str | None) -> bool:
	approver = login_of(approval)
	return (approver is not None and approver not in (pr_author, login_of(request))
			and approval.get("authorAssociation") in TRUSTED
			and (approval.get("submittedAt") or "") > (request.get("submittedAt") or "")
			and None not in (commit_of(approval), commit_of(request))
			and commit_of(approval) != commit_of(request))


def judge_reviews(pr: dict) -> tuple[bool, list[dict], list[str]]:
	"""(approved, superseded change requests, reasons it is not approved)"""
	decision = pr.get("reviewDecision") or "NONE"
	if decision == "APPROVED":
		return True, [], []
	if decision != "CHANGES_REQUESTED":
		return False, [], ["review decision is %s" % decision]
	standing = standing_reviews(pr.get("reviews") or [])
	approvals = [r for r in standing if r["state"] == "APPROVED"]
	requests = [r for r in standing if r["state"] == "CHANGES_REQUESTED"]
	superseded, reasons = [], []
	for request in requests:
		by = next((a for a in approvals if supersedes(a, request, login_of(pr))), None)
		if by is None:
			reasons.append("%s requested changes; no later approval of newer commits from another reviewer" % login_of(request))
		else:
			superseded.append({"reviewer": login_of(request), "review_id": request.get("id"),
							   "requested_at": request.get("submittedAt"), "approved_by": login_of(by),
							   "approved_at": by.get("submittedAt"), "approved_commit": commit_of(by)})
	if not requests:
		reasons.append("GitHub reports changes requested but no standing request was found")
	return not reasons, superseded, reasons


def judge(pr: dict, solo: bool = False, require_checks: bool = False) -> dict:
	reasons = []
	if pr.get("state") != "OPEN":
		reasons.append("state is %s" % pr.get("state"))
	if pr.get("mergeable") == "CONFLICTING":
		reasons.append("conflicts with its base")
	checks = newest_runs(pr.get("statusCheckRollup") or [])
	if require_checks and not checks:
		reasons.append("no checks ran (skipped runs do not count)")
	reasons += ["check %s is %s" % (check_label(c), outcome(c)) for c in checks if not passes(c)]
	approved, superseded, review_reasons = judge_reviews(pr)
	if not solo:
		reasons += review_reasons
	return {"pr": pr.get("number"), "ready": not reasons, "reasons": reasons,
			"checks": [{"name": check_label(c), "result": outcome(c), "passes": passes(c),
						"url": c.get("detailsUrl") or c.get("targetUrl")} for c in checks],
			"review": {"decision": pr.get("reviewDecision") or "NONE", "approved": approved},
			"merge_state": pr.get("mergeStateStatus"), "superseded": superseded}


def main(argv: list[str]) -> int:
	flags = {a for a in argv if a.startswith("-")}
	targets = [a for a in argv if not a.startswith("-")]
	if flags - {"--solo", "--require-checks"} or len(targets) != 1:
		print(__doc__, file=sys.stderr)
		return 2
	try:
		done = subprocess.run(["gh", "pr", "view", targets[0], "--json", FIELDS], capture_output=True, text=True, timeout=60)
		if done.returncode != 0:
			print(done.stderr.strip() or "gh pr view failed", file=sys.stderr)
			return 2
		pr = json.loads(done.stdout)
	except (OSError, subprocess.TimeoutExpired, ValueError) as error:
		print("gh pr view failed: %s" % error, file=sys.stderr)
		return 2
	result = judge(pr, "--solo" in flags, "--require-checks" in flags)
	print(json.dumps(result, indent=2))
	return 0 if result["ready"] else 1


if __name__ == "__main__":
	sys.exit(main(sys.argv[1:]))
