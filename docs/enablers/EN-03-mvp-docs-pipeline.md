---
id: EN-03
title: Push-to-main Docs and SENA Draft Pipeline
labels: [enabler, story, qa]
status: in-progress
assignee: johanjaguardev
due: 2027-01-04
---

## Description
On push to `main`, generate documentation under `docs/` and a draft under `docs/sena-drafts/` marked `PENDING_INSTRUCTOR_FORMAT`, without including official SENA formats or secrets.

## Tasks
- [ ] Workflow `on: push: branches: [main]`
- [ ] `scripts/generate_sena_doc.py` (reads `docs/`, fills template)
- [ ] `docs/sena-drafts/template.md` with placeholder
- [ ] Output `docs/sena-drafts/YYYY-MM-DD-*.md`

## Acceptance Criteria
- Push to main triggers generation.
- Draft flagged as pending official format.
- No official formats or secrets included.