#!/usr/bin/env python3
"""Sync local docs (*.md) -> GitHub Issues -> Project v2 -> Wiki.
Idempotent: matches Issues by ID in title/frontmatter, updates instead of duplicating.
Creates missing labels automatically. Applies default assignee and optional due date in Project v2.
"""
import json
import os
import re
import subprocess
from pathlib import Path

REPO = "johanjaguardev/tendencIA"
PROJECT_NUMBER = 3
PROJECT_OWNER = "johanjaguardev"
DEFAULT_ASSIGNEE = "johanjaguardev"
WIKI_DIR = Path(os.environ.get("WIKI_DIR", "/tmp/tendencIA.wiki"))
DOCS_DIRS = [Path("docs/enablers"), Path("docs/hu")]
START_ENABLERS = "<!-- AUTO:enablers:start -->"
END_ENABLERS = "<!-- AUTO:enablers:end -->"
START_BOARD = "<!-- AUTO:board:start -->"
END_BOARD = "<!-- AUTO:board:end -->"

def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"{cmd} failed: {r.stderr}")
    return r.stdout

def parse_frontmatter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip("[]").replace('"', '')
    return fm, text[m.end():]

def ensure_labels(labels):
    for l in labels:
        l = l.strip()
        if not l:
            continue
        run(["gh", "label", "create", l, "--repo", REPO,
             "--color", "ededed", "--force"], check=False)

def collect_docs():
    items = []
    for d in DOCS_DIRS:
        if not d.exists():
            continue
        for p in sorted(d.glob("*.md")):
            raw = p.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(raw)
            ident = fm.get("id", "").upper()
            if not ident:
                continue
            status = fm.get("status", "in-progress").lower()
            labels = [x.strip() for x in fm.get("labels", "enabler,story,qa").split(",") if x.strip()]
            items.append({
                "id": ident,
                "title": f"{ident}: {fm.get('title', p.stem)}",
                "labels": labels,
                "status": status,
                "assignee": fm.get("assignee", DEFAULT_ASSIGNEE).strip() or DEFAULT_ASSIGNEE,
                "due": fm.get("due", "").strip(),
                "body": body.strip() or raw,
            })
    return items

def list_issues():
    out = run(["gh", "issue", "list", "--repo", REPO, "--state", "all",
               "--json", "number,title,state,labels,milestone", "--limit", "200"])
    return json.loads(out)

def find_issue_by_id(issues, ident):
    prefix = f"{ident}:"
    for i in issues:
        if i["title"].upper().startswith(prefix):
            return i
    return None

def upsert_issue(item, existing):
    ensure_labels(item["labels"])
    state = "closed" if item["status"] in ("done", "merged") else "open"
    if existing:
        num = existing["number"]
        run(["gh", "issue", "edit", str(num), "--repo", REPO,
             "--title", item["title"], "--body", item["body"],
             "--add-label", ",".join(item["labels"]),
             "--add-assignee", item["assignee"]])
        if state == "closed":
            run(["gh", "issue", "close", str(num), "--repo", REPO, "--reason", "completed"], check=False)
        else:
            run(["gh", "issue", "reopen", str(num), "--repo", REPO], check=False)
        return num, "updated"
    out = run(["gh", "issue", "create", "--repo", REPO,
               "--title", item["title"], "--body", item["body"],
               "--label", ",".join(item["labels"]),
               "--assignee", item["assignee"]])
    num = int(re.search(r"/issues/(\d+)", out).group(1))
    if state == "closed":
        run(["gh", "issue", "close", str(num), "--repo", REPO, "--reason", "completed"], check=False)
    return num, "created"

def add_to_project(num):
    url = f"https://github.com/{REPO}/issues/{num}"
    run(["gh", "project", "item-add", str(PROJECT_NUMBER),
         "--owner", PROJECT_OWNER, "--url", url], check=False)

def set_due_date(num, due):
    if not due:
        return
    # 1) get item id for issue in project
    q = f'''
    query {{
      repository(owner: "{PROJECT_OWNER}", name: "tendencIA") {{
        issue(number: {num}) {{
          projectItems(first: 10) {{
            nodes {{
              id
              project {{ number }}
            }}
          }}
        }}
      }}
    }}'''
    raw = run(["gh", "api", "graphql", "-f", f"query={q}"])
    data = json.loads(raw)
    items = data.get("data", {}).get("repository", {}).get("issue", {}).get("projectItems", {}).get("nodes", [])
    item_id = None
    for it in items:
        if it.get("project", {}).get("number") == PROJECT_NUMBER:
            item_id = it["id"]
            break
    if not item_id:
        print(f"WARN no project item for #{num}")
        return

    # 2) find field id for "Due date" (or "Target date") in project
    q2 = f'''
    query {{
      organization(login: "{PROJECT_OWNER}") {{
        projectV2(number: {PROJECT_NUMBER}) {{
          fields(first: 50) {{
            nodes {{
              ... on ProjectV2FieldCommon {{ id name }}
            }}
          }}
        }}
      }}
    }}'''
    # Projects v2 can be user-owned, so try user query too
    q2_user = q2.replace("organization(login:", "user(login:")
    raw2 = run(["gh", "api", "graphql", "-f", f"query={q2_user}"], check=False)
    if not raw2.strip():
        raw2 = run(["gh", "api", "graphql", "-f", f"query={q2}"])
    data2 = json.loads(raw2)
    project_node = data2.get("data", {}).get("user", {}).get("projectV2") or data2.get("data", {}).get("organization", {}).get("projectV2")
    field_id = None
    for f in project_node.get("fields", {}).get("nodes", []):
        if f and f.get("name", "").lower() in ("due date", "target date"):
            field_id = f["id"]
            break
    if not field_id:
        print(f"WARN no Due date/Target date field in project {PROJECT_NUMBER}")
        return

    # 3) mutation update field value
    mut = '''
    mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $date: Date!) {
      updateProjectV2ItemFieldValue(input: {
        projectId: $projectId,
        itemId: $itemId,
        fieldId: $fieldId,
        value: { date: $date }
      }) { projectV2Item { id } }
    }'''
    # get project node id
    raw3 = run(["gh", "api", "graphql", "-f", f'''query={{ user(login: "{PROJECT_OWNER}") {{ projectV2(number: {PROJECT_NUMBER}) {{ id }} }} }}'''], check=False)
    if not raw3.strip():
        raw3 = run(["gh", "api", "graphql", "-f", f'''query={{ organization(login: "{PROJECT_OWNER}") {{ projectV2(number: {PROJECT_NUMBER}) {{ id }} }} }}'''])
    d3 = json.loads(raw3)
    project_id = (d3.get("data", {}).get("user") or d3.get("data", {}).get("organization"))["projectV2"]["id"]

    run(["gh", "api", "graphql", "-f", f"query={mut}",
         "-F", f"projectId={project_id}", "-F", f"itemId={item_id}",
         "-F", f"fieldId={field_id}", "-F", f"date={due}"], check=False)

def upsert_marked(path: Path, start: str, end: str, content: str):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{start}\n{content}\n{end}"
    if start in text and end in text:
        pre, post = text.split(start)[0], text.split(end)[1]
        path.write_text(pre + block + post, encoding="utf-8")
    else:
        sep = "\n\n" if text and not text.endswith("\n") else "\n"
        path.write_text(text + sep + block + "\n", encoding="utf-8")

def render_table(issues):
    lines = ["| # | Title | State | Labels | Milestone |", "|---|---|---|---|---|"]
    for i in sorted(issues, key=lambda x: x["number"]):
        if i["state"] != "OPEN":
            continue
        labels = ", ".join(l["name"] for l in i.get("labels", []))
        ms = (i.get("milestone") or {}).get("title", "")
        lines.append(f"| {i['number']} | {i['title']} | {i['state']} | {labels} | {ms} |")
    return "\n".join(lines)

def render_board(issues):
    open_i = [i for i in issues if i["state"] == "OPEN"]
    lines = [f"### Open ({len(open_i)})", "", "| # | Title | Labels |", "|---|---|---|"]
    for i in sorted(open_i, key=lambda x: x["number"]):
        labels = ", ".join(l["name"] for l in i.get("labels", []))
        lines.append(f"| {i['number']} | {i['title']} | {labels} |")
    return "\n".join(lines)

def main():
    docs = collect_docs()
    issues = list_issues()
    for item in docs:
        existing = find_issue_by_id(issues, item["id"])
        num, action = upsert_issue(item, existing)
        print(f"{action.upper():7} #{num} {item['title']}")
        add_to_project(num)
        set_due_date(num, item.get("due", ""))

    issues = list_issues()
    table = render_table(issues)
    board = render_board(issues)

    WIKI_DIR.mkdir(parents=True, exist_ok=True)
    upsert_marked(WIKI_DIR / "Enablers-y-HU.md", START_ENABLERS, END_ENABLERS, table)
    upsert_marked(WIKI_DIR / "Home.md", START_BOARD, END_BOARD, board)

    run(["git", "add", "-A"], cwd=WIKI_DIR)
    status = run(["git", "status", "--porcelain"], cwd=WIKI_DIR)
    if not status.strip():
        print("No wiki changes.")
        return
    run(["git", "config", "user.email", "actions@github.com"], cwd=WIKI_DIR)
    run(["git", "config", "user.name", "GitHub Actions"], cwd=WIKI_DIR)
    run(["git", "commit", "-m", "chore(wiki): sync issues and board"], cwd=WIKI_DIR)
    run(["git", "push", "origin", "master"], cwd=WIKI_DIR)

if __name__ == "__main__":
    main()