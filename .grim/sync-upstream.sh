#!/usr/bin/env bash
# GRIMSTAC fork sync: bring upstream releases/fixes/features into this fork without losing the GRIM branding layer.
#   .grim/sync-upstream.sh --check            what's new upstream, latest release tag, likely conflict files (changes nothing)
#   .grim/sync-upstream.sh                    merge upstream/<branch> into a new branch sync/upstream-<date> and run the brand check
#   .grim/sync-upstream.sh --tag v1.2.3       merge a specific upstream release tag instead of the branch tip
# Then review + test, and merge the sync branch (or the PR the scheduled workflow opens) into main.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
# shellcheck disable=SC1091
. .grim/upstream.env   # UPSTREAM_URL, UPSTREAM_BRANCH, FORK_BRANCH
mode=merge; tag=""
while [ $# -gt 0 ]; do case "$1" in --check) mode=check;; --tag) tag="${2:?tag}"; shift;; *) echo "unknown arg $1" >&2; exit 2;; esac; shift; done

git remote get-url upstream >/dev/null 2>&1 || git remote add upstream "$UPSTREAM_URL"
git config merge.ours.driver true            # lets .gitattributes keep GRIM brand binaries on conflict
if [ "$(git rev-parse --is-shallow-repository)" = true ]; then git fetch --unshallow origin 2>/dev/null || true; fi
git fetch upstream --tags --force --quiet
target="${tag:-upstream/$UPSTREAM_BRANCH}"
base="$(git merge-base HEAD "$target" 2>/dev/null || true)"

latest_tag="$(git tag --list --sort=-v:refname 'v[0-9]*' | head -1 || true)"
behind="$( [ -n "$base" ] && git rev-list --count "HEAD..$target" || echo '?')"
echo "upstream: $UPSTREAM_URL ($UPSTREAM_BRANCH)  latest tag: ${latest_tag:-none}  commits behind: $behind"
if [ "$mode" = check ]; then
  if [ -n "$base" ]; then
    echo "--- files GRIM changed that upstream also changed since the merge base (possible conflicts) ---"
    comm -12 <(git diff --name-only "$base" HEAD | sort) <(git diff --name-only "$base" "$target" | sort) || true
  fi
  exit 0
fi

git diff --quiet && git diff --cached --quiet || { echo "working tree not clean" >&2; exit 1; }
git checkout "$FORK_BRANCH" --quiet
br="sync/upstream-$(date +%Y%m%d)"; git checkout -B "$br" --quiet
if git merge --no-edit "$target"; then
  echo "merged $target cleanly into $br"
else
  echo; echo "CONFLICTS - resolve these, then 'git commit':"; git diff --name-only --diff-filter=U; exit 1
fi
[ -x .grim/post-merge.sh ] && .grim/post-merge.sh
.grim/brand-check.sh
echo; echo "OK: review/test on branch $br, then: git checkout $FORK_BRANCH && git merge --ff-only $br && git push"
