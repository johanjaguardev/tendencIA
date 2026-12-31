---
id: EN-04
title: Local AI Reads Wiki and Generates User Stories
labels: [enabler, story, qa]
status: in-progress
assignee: johanjaguardev
due: 2027-01-05
---

## Description
Connect the local Wiki clone to Aider/ollmcp so `qwen2.5:7b` reads legacy content and generates user stories and drafts.

## Tasks
- [ ] Confirm `~/proyectos/tendencIA.wiki` clone
- [ ] Aider/ollmcp with `qwen2.5:7b` pointing to `100.108.163.6:11434`
- [ ] Generate `docs/hu/HU-XX.md` from `Legacy-SENA-ecommerce.md`
- [ ] Push triggers EN-02 (Wiki sync)

## Acceptance Criteria
- AI reads legacy from local Wiki.
- Generates at least one HU with YAML frontmatter.
- Flow is documented and reproducible.