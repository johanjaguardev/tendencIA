---
id: EN-08
title: Link PRs to Issues, Project and Wiki
labels: [enabler, ci, docs]
status: todo
due: 2027-01-01
assignee: johanjaguardev
---

## Scope
Define and automate how every Pull Request is linked to a specific Issue/Enabler, appears in GitHub Project 3, and is reflected in the Wiki.

## Tasks
- [ ] Document convention: PR title must include issue ID (e.g., `feat(EN-05): ...` or `HU-01: ...`)
- [ ] Configure PR template requiring `Closes #<id>` / `Refs #<id>`
- [ ] Enable Project 3 built-in workflow `Pull request linked to issue`
- [ ] Ensure Project 3 shows `Linked pull requests` column populated
- [ ] Extend `scripts/sync_tasks_to_gh_and_wiki.py` to include linked PR number/url in Wiki table (optional column `PR`)
- [ ] Verify a test PR updates Project and Wiki automatically

## Acceptance Criteria
- A PR opened with `Closes #<issue>` shows the issue under `Linked pull requests` in Project 3.
- Wiki page for the enabler/HU shows the linked PR (number or URL).
- No manual steps needed beyond opening the PR with the correct reference.
