#!/usr/bin/env python3
"""Print the newest published anomalyco/opencode release tag for a major.

    python3 resolve-upstream-release.py 1   # e.g. v1.19.6
    python3 resolve-upstream-release.py 2   # e.g. v2.4.3

GitHub's "latest release" only ever names one release (upstream keeps it on
1.x while 2.x ships alongside), so this lists releases instead and picks the
highest vMAJOR.MINOR.PATCH that is neither a draft nor a prerelease.

Uses GITHUB_TOKEN or GH_TOKEN for the API call when set.
"""

import json
import os
import re
import sys
import urllib.request

REPO = "anomalyco/opencode"
MAX_PAGES = 5  # releases are newest-first; 5 × 100 covers months of releases


def pick(releases: list, major: str):
    """Highest non-draft, non-prerelease vMAJOR.x.y tag in `releases`."""
    pattern = re.compile(rf"^v{re.escape(major)}\.(\d+)\.(\d+)$")
    best = None
    for r in releases:
        if r.get("draft") or r.get("prerelease"):
            continue
        m = pattern.match(r.get("tag_name", ""))
        if not m:
            continue
        key = (int(m.group(1)), int(m.group(2)))
        if best is None or key > best[0]:
            best = (key, r["tag_name"])
    return best[1] if best else None


def fetch_page(page: int) -> list:
    url = f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: resolve-upstream-release.py MAJOR")
    major = sys.argv[1]
    for page in range(1, MAX_PAGES + 1):
        releases = fetch_page(page)
        tag = pick(releases, major)
        # The first page containing this major holds its newest releases.
        if tag:
            print(tag)
            return
        if len(releases) < 100:
            break
    sys.exit(f"no published v{major}.x.y release found in {REPO}")


if __name__ == "__main__":
    main()
