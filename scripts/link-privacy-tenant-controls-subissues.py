#!/usr/bin/env python3
"""Attach this already authorized finite issue tree using an authenticated gh CLI.
This is a publication helper, not a Prime Agent audit worker task.
Default: inspect only. Pass --apply to create missing native links.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO = "TechsioCZ/ontos-analysis"
ROOT_NUMBER = 12
ROOT_ID = 6603224669
SPEC = Path(__file__).resolve().parents[1] / "audit-specs/2026-11-privacy-tenant-controls/specification.json"

def run_gh(args):
    p = subprocess.run(["gh", *args], text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError("GitHub CLI request failed: " + " ".join(args[:3]) + "\n" + p.stderr.strip())
    return p.stdout

def api(route, *args):
    return json.loads(run_gh(["api", route, *args]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Create missing native relations in ontos-analysis only")
    args = parser.parse_args()
    if shutil.which("gh") is None:
        raise RuntimeError("GitHub CLI is required; nothing changed.")
    run_gh(["auth", "status"])
    data = json.loads(SPEC.read_text(encoding="utf-8"))
    meta = data["metadata"]
    if (meta["working_repository"], meta["root_issue_number"], meta["root_issue_id"]) != (REPO, ROOT_NUMBER, ROOT_ID):
        raise RuntimeError("Unexpected repository or root identity; nothing changed.")
    features = data["features"]
    if len(features) != 25 or len({f["issue_number"] for f in features}) != 25:
        raise RuntimeError("Expected exactly 25 distinct existing children.")
    root = api(f"repos/{REPO}/issues/{ROOT_NUMBER}")
    if root["id"] != ROOT_ID or "ontos-privacy-tenant-controls:2026-11:ROOT" not in (root.get("body") or ""):
        raise RuntimeError("Root marker or identity mismatch.")
    existing = api(f"repos/{REPO}/issues/{ROOT_NUMBER}/sub_issues?per_page=100")
    existing_ids = {i["id"] for i in existing}
    plan = []
    expected_parent = f"https://api.github.com/repos/{REPO}/issues/{ROOT_NUMBER}"
    # Validate every target before any mutation. Never silently reparent.
    for feature in features:
        number, expected_id = feature["issue_number"], feature["issue_id"]
        issue = api(f"repos/{REPO}/issues/{number}")
        marker = "ontos-privacy-tenant-controls:2026-11:" + feature["key"]
        if issue["id"] != expected_id or marker not in (issue.get("body") or ""):
            raise RuntimeError(f"Child identity/marker mismatch at #{number}.")
        if issue.get("parent_issue_url") not in (None, expected_parent):
            raise RuntimeError(f"Refusing to reparent #{number} from another parent.")
        if expected_id in existing_ids:
            print(f"Already linked: {feature['key']} #{number}")
        else:
            plan.append((number, expected_id, feature["key"]))
    if not args.apply:
        print(json.dumps({"mode":"CHECK_ONLY", "missing":[{"number":n,"id":i,"key":k} for n,i,k in plan]}, ensure_ascii=False))
        print("To apply this reviewed finite tree: python3 scripts/link-privacy-tenant-controls-subissues.py --apply")
        return
    for number, issue_id, key in plan:
        api(f"repos/{REPO}/issues/{ROOT_NUMBER}/sub_issues", "--method", "POST", "-F", f"sub_issue_id={issue_id}")
        print(f"Linked: {key} #{number}")
    final = api(f"repos/{REPO}/issues/{ROOT_NUMBER}/sub_issues?per_page=100")
    expected = {f["issue_id"] for f in features}
    actual = {i["id"] for i in final}
    if not expected.issubset(actual):
        raise RuntimeError("Native relation verification failed; rerun is idempotent.")
    print(json.dumps({"status":"VERIFIED", "root":ROOT_NUMBER, "expected_children":25, "additional_existing_ids":sorted(actual-expected)}))

if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, KeyError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
