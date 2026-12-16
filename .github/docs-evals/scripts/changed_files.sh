#!/usr/bin/env bash
# List the Markdown files a pull request changes in the published content folders.
#
# Usage: changed_files.sh [base]
#   base  Git ref to compare with. Defaults to HEAD^1, which is the base branch
#         tip when the workflow checks out a pull request merge commit.
#
# Writes the list, one path per line, to ${RUNNER_TEMP:-/tmp}/changed-md.txt and
# sets these outputs when run in GitHub Actions:
#   list   path of that file
#   count  number of files
#   files  the same paths as a JSON array
set -euo pipefail

base="${1:-HEAD^1}"
list="${RUNNER_TEMP:-/tmp}/changed-md.txt"

# Keep this folder list in step with .vale.ini and gitbook-docs.yaml.
git -c core.quotePath=false diff --name-only --diff-filter=ACMR "$base" HEAD -- '*.md' \
  | grep -E '^(documentation|developers|changelog|guides|policies)/' > "$list" || true

count=$(wc -l < "$list" | tr -d ' ')
files=$(jq -R . < "$list" | jq -sc .)

if [ -n "${GITHUB_OUTPUT:-}" ]; then
  {
    echo "list=$list"
    echo "count=$count"
    echo "files=$files"
  } >> "$GITHUB_OUTPUT"
fi
echo "$count changed Markdown file(s) in the content folders."
