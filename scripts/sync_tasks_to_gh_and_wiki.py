#!/usr/bin/env python3
"""Sync tendencIA Issues with the GitHub Wiki.

Only updates content between AUTO markers. Never removes or overwrites
EN-01, BASELINE, or hand-written sections.
"""
import json
import os
import subprocess
from pathlib import Path

REPO = "johanjaguardev/tendencIA"
WIKI_DIR = Path(os.environ.get("WIKI_DIR", "/tmp/tendencIA.wiki"))

START_ENABLERS = "<!-- AUTO:enablers:start -->"
END_ENABLERS = "<!-- AUTO:enablers:end -->"
START_BOARD = "<!-- AUTO:board:start -->"
END_BOARD = "<!-- AUTO:board:end -->"

def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout

def get_issues():
    out = run([
        "gh", "issue", "list", "--repo", REPO, "--state", "all",
        "--json", "number,title,state,labels,milestone", "--limit", "200"
    ])
    return json.loads(out)

def render_table(issues):
    lines = [
        "| # | Title | State | Labels | Milestone |",
        "|---|---|---|---|---|"
    ]
    for i in issues:
        labels = ", ".join(l["name"] for l in i.get("labels", []))
        ms = (i.get("milestone") or {}).get("title", "")
        lines.append(f"| {i['number']} | {i['title']} | {i['state']} | {labels} | {ms} |")
    return "\n".join(lines)

def upsert_marked(path: Path, start: str, end: str, content: str):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{start}\n{content}\n{end}"
    if start in text and end in text:
        pre = text.split(start)[0]
        post = text.split(end)[1]
        path.write_text(pre + block + post, encoding="utf-8")
    else:
        # Append only; do not touch existing content
        sep = "\n\n" if text and not text.endswith("\n") else "\n"
        path.write_text(text + sep + block + "\n", encoding="utf-8")

def main():
    issues = get_issues()
    table = render_table(issues)

    WIKI_DIR.mkdir(parents=True, exist_ok=True)

    # Preserve EN-01/BASELINE: only touch AUTO blocks
    upsert_marked(
        WIKI_DIR / "Enablers-y-HU.md",
        START_ENABLERS, END_ENABLERS,
        "### Auto-generated issues\n\n" + table,
    )
    upsert_marked(
        WIKI_DIR / "Home.md",
        START_BOARD, END_BOARD,
        "### Auto-generated board\n\n" + table,
    )

    run(["git", "add", "-A"], cwd=WIKI_DIR)
    status = run(["git", "status", "--porcelain"], cwd=WIKI_DIR)
    if not status.strip():
        print("No wiki changes.")
        return
    run(["git", "commit", "-m", "chore(wiki): sync issues"], cwd=WIKI_DIR)
    run(["git", "push", "origin", "master"], cwd=WIKI_DIR)

if __name__ == "__main__":
    main()