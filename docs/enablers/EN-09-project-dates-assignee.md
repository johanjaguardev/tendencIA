---
id: EN-09
title: Project Dates and Default Assignee
labels: [enabler, ci]
status: done
assignee: johanjaguardev
due: 2026-12-31
---

## Scope
Make roadmap dates and default assignee visible and automatic in GitHub Project 3 and in generated Issues from local `docs/**/*.md`.

## Tasks
- [ ] Add default assignee `johanjaguardev` in `scripts/sync_tasks_to_gh_and_wiki.py` (`collect_docs` fallback + `gh issue create/edit --add-assignee`)
- [ ] Read optional `due:` from frontmatter and set Project 3 due/date field via GraphQL (`updateProjectV2ItemFieldValue`)
- [ ] Add `due` field in existing EN-05..08 and HU-01 frontmatter
- [ ] Verify roadmap view in Project 3 shows dated bars for EN-05..08 and HU-01
- [ ] Document convention in `docs/enablers/README` or comment in script

## Acceptance Criteria
- Any new `.md` without `assignee` is assigned to `johanjaguardev`.
- Issues created/updated from `.md` with `due:` show date in Project 3 roadmap.
- Existing issues can be backfilled by running the sync script.
