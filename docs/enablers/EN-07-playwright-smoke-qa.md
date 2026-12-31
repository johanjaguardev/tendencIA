---
id: EN-07
title: Playwright Smoke QA for MVP Hola Mundo
labels: [enabler, qa]
status: todo
assignee: johanjaguardev
due: 2027-01-02
---

## Scope
Add a minimal smoke test with Playwright for the MVP "Hola Mundo" (`src/index.html` / base app), verifying page load, basic render, and no console errors.

## Tasks
- [ ] Add Playwright config and smoke test
- [ ] Verify page loads and renders expected `h1`/`p`
- [ ] Verify no console errors
- [ ] Run test locally and ensure green

## Acceptance Criteria
- Smoke test runs locally and passes.
- Fails if `h1` is missing or console errors appear.
