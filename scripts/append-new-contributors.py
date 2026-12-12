#!/usr/bin/env python3
"""
Add NEW contributors to the hand-curated contributor wall in README.md.

The wall (between <!-- CONTRIBUTOR-WALL-START --> and <!-- CONTRIBUTOR-WALL-END -->) is kept as it is:
nobody is removed, reordered or recounted. This script only looks at recently merged pull requests,
finds authors who are not on the wall yet, and appends them at the end in the same card format.
If nobody is new, README.md is not touched.

Usage:
  python3 scripts/append-new-contributors.py [--pages N|all] [--dry-run]

Environment:
  GITHUB_TOKEN       token for the GitHub API (optional locally: 60 requests/hour without one)
  GITHUB_REPOSITORY  owner/name (default: SAPTARSHI-coder/EaseMotion-css)
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

README = "README.md"
START = "<!-- CONTRIBUTOR-WALL-START -->"
END = "<!-- CONTRIBUTOR-WALL-END -->"
CELLS_PER_ROW = 4

CELL = ('<td align="center" width="25%"><a href="https://github.com/{login}">'
        '<img src="https://avatars.githubusercontent.com/{login}?s=64" width="56" height="56" alt="{login}" '
        'style="border-radius:50%;margin:4px"/><br/><sub><b>{login}</b></sub><br/><sub>{prs}</sub></a></td>')


def api(path, token):
    url = path if path.startswith("http") else f"https://api.github.com{path}"
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "easemotion-contributor-wall",
        **({"Authorization": f"Bearer {token}"} if token else {}),
    })
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as err:
            if err.code in (403, 429, 502, 503) and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise


def merged_authors(repo, token, pages, owner):
    """Authors of merged PRs among the most recently updated closed PRs, newest first."""
    authors = {}
    page = 1
    while pages == "all" or page <= int(pages):
        batch = api(f"/repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=100&page={page}", token)
        if not batch:
            break
        for pr in batch:
            user = pr.get("user") or {}
            login = user.get("login")
            if not pr.get("merged_at") or not login:
                continue
            if user.get("type") == "Bot" or login.endswith("[bot]") or login.lower() == owner.lower():
                continue
            authors[login] = authors.get(login, 0) + 1
        page += 1
    return authors


def merged_pr_count(repo, login, token, fallback):
    """Exact merged-PR count via search (falls back to the count seen in the scanned pages)."""
    try:
        query = urllib.parse.quote(f"repo:{repo} is:pr is:merged author:{login}")
        result = api(f"/search/issues?q={query}&per_page=1", token)
        time.sleep(2.5)  # search API: 30 requests/minute
        return max(int(result.get("total_count", 0)), fallback)
    except urllib.error.HTTPError:
        return fallback


def pr_label(count):
    return f"{count:,} PR" + ("" if count == 1 else "s")


def append_cells(wall, new_cells):
    """Fill the last (partial) row first, then add new rows of CELLS_PER_ROW."""
    table_end = wall.rindex("</table>")
    body, tail = wall[:table_end], wall[table_end:]
    last_row_end = body.rindex("</tr>")
    last_row_start = body.rindex("<tr>", 0, last_row_end)
    free = CELLS_PER_ROW - body[last_row_start:last_row_end].count("<td")
    fill, rest = new_cells[:max(free, 0)], new_cells[max(free, 0):]
    body = body[:last_row_end] + "".join(fill) + body[last_row_end:]
    rows = ["<tr>" + "".join(rest[i:i + CELLS_PER_ROW]) + "</tr>" for i in range(0, len(rest), CELLS_PER_ROW)]
    if rows:
        body = body.rstrip("\n") + "\n" + "\n".join(rows) + "\n"
    return body + tail


def update_totals(text, total):
    """Update the three places that state the total (badge, heading, footer). Usernames are left alone."""
    text = re.sub(r"(badge/contributors-)\d+(%2B)", rf"\g<1>{total}\g<2>", text)
    text = re.sub(r"(### 🎉 )\d+( Contributors)", rf"\g<1>{total}\g<2>", text)
    text = re.sub(r"(All-Contributors Wall · )\d+( Verified Contributors)", rf"\g<1>{total}\g<2>", text)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pages", default="3", help="pages of 100 recently closed PRs to scan, or 'all'")
    parser.add_argument("--dry-run", action="store_true", help="print who would be added; don't write README.md")
    args = parser.parse_args()
    if args.pages != "all" and not args.pages.isdigit():
        parser.error("--pages must be a number or 'all'")

    repo = os.environ.get("GITHUB_REPOSITORY", "SAPTARSHI-coder/EaseMotion-css")
    owner = repo.split("/")[0]
    token = os.environ.get("GITHUB_TOKEN", "")

    text = open(README, encoding="utf-8").read()
    if START not in text or END not in text:
        sys.exit("Contributor wall markers not found in README.md; nothing changed.")
    start, end = text.index(START), text.index(END)
    wall = text[start:end]
    on_wall = {login.lower() for login in re.findall(r'alt="([^"]+)"', wall)}

    authors = merged_authors(repo, token, args.pages, owner)
    new = [login for login in authors if login.lower() not in on_wall]
    print(f"On the wall: {len(on_wall)} · merged-PR authors scanned: {len(authors)} · new: {len(new)}")
    if not new:
        print("Nobody new. README.md left unchanged.")
        return

    cells = []
    for login in new:
        count = merged_pr_count(repo, login, token, authors[login])
        print(f"  + {login} ({pr_label(count)})")
        cells.append(CELL.format(login=login, prs=pr_label(count)))

    if args.dry_run:
        print("Dry run: README.md not written.")
        return

    total = len(on_wall) + len(new)
    text = text[:start] + append_cells(wall, cells) + text[end:]
    text = update_totals(text, total)
    with open(README, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"Added {len(new)} contributor(s). Wall total is now {total}.")


if __name__ == "__main__":
    main()
