---
id: EN-10
title: Fix Target Date field ID in Project 3
labels: [enabler, ci]
status: done
assignee: johanjaguardev
due: 2026-12-30
---

## Scope
Fix `set_due_date()` in `scripts/sync_tasks_to_gh_and_wiki.py` so it writes `due` dates from frontmatter into Project 3's `Target Date` field using the fixed field ID (`PVTF_lAHOBSfuys4BeciCzhvi2Z4`), instead of searching the field by name.

## Tasks
- [x] Add `TARGET_DATE_FIELD_ID` constant in the sync script
- [x] Replace field-name lookup with fixed ID inside `set_due_date()`
- [x] Verify mutation updates `Target Date` for issue `#26` (EN-05)
- [x] Verify `View 3` roadmap shows bars when `Target date → Target Date` is selected

## Acceptance Criteria
- `Target Date` is populated for EN-05..09 and HU-01 when running sync.
- Roadmap view displays dated bars.
