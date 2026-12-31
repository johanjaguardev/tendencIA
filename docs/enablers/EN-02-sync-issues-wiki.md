---
id: EN-02
title: Automatic Issues to Wiki Sync
labels: [enabler, story, qa]
status: done
assignee: johanjaguardev
due: 2026-12-30
---

## Description
Automate publishing Issues/HU/Enablers to `tendencIA.wiki.git` and update the `Home.md` board, without touching baseline or hand-written content.

## Tasks
- [ ] `scripts/sync_tasks_to_gh_and_wiki.py`
- [ ] `.github/workflows/sync-issue-to-wiki.yml`
- [ ] `<!-- AUTO:board:... -->` markers in `Home.md`
- [ ] `<!-- AUTO:enablers:... -->` markers in `Enablers-y-HU.md`
- [ ] Ensure `EN-01` and `BASELINE.md` remain visible

## Acceptance Criteria
- Opening/editing/closing an Issue updates the Wiki.
- Workflow does not fail when Ollama is unreachable.
- `EN-01` shows `done` and `BASELINE` is preserved.
- Hand-written content is preserved.