#!/usr/bin/env bash
# One-time, PO-authorized native attachment of existing C→D audit issues #2..#11 to root #1.
# Run manually in an environment with authenticated GitHub CLI (gh). NOT an audit worker task.
set -euo pipefail

repo="TechsioCZ/ontos-analysis"
parent_number=1
expected=(2 3 4 5 6 7 8 9 10 11)

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI (gh) is required; nothing changed." >&2
  exit 2
fi
if ! gh auth status >/dev/null 2>&1; then
  echo "GitHub CLI is not authenticated; nothing changed." >&2
  exit 2
fi

# Idempotency: read native children, not the markdown checklist.
existing="$(gh api "repos/$repo/issues/$parent_number/sub_issues?per_page=100" --jq '.[].number')"
for number in "${expected[@]}"; do
  if grep -qx "$number" <<<"$existing"; then
    printf 'already linked: #%s\n' "$number"
    continue
  fi

  # Never reparent silently.
  current_parent="$(gh api "repos/$repo/issues/$number/parent" --jq '.number' 2>/dev/null || true)"
  if [[ -n "$current_parent" && "$current_parent" != "$parent_number" ]]; then
    printf 'refusing to reparent #%s from #%s\n' "$number" "$current_parent" >&2
    exit 3
  fi

  issue_id="$(gh api "repos/$repo/issues/$number" --jq '.id')"
  if [[ ! "$issue_id" =~ ^[0-9]+$ ]]; then
    printf 'no valid id for #%s\n' "$number" >&2
    exit 3
  fi

  gh api --method POST "repos/$repo/issues/$parent_number/sub_issues" -F "sub_issue_id=$issue_id" >/dev/null
  printf 'linked #%s under #%s\n' "$number" "$parent_number"
done

echo 'Native sub-issues now:'
gh api "repos/$repo/issues/$parent_number/sub_issues?per_page=100" --jq '.[].number'
