---
id: EN-01
title: Aider + Ollama Local Configuration
labels: [enabler, story, qa]
status: done
merged_in: 9051849
assignee: johanjaguardev
due: 2026-12-30
---

## Description
Configure Aider to use local `qwen2.5:7b` via remote Ollama (`100.108.163.6:11434`), with auto-commits disabled and secrets/caches excluded.

## Delivered
- [x] `.aider.conf.yml` (`model: ollama_chat/qwen2.5:7b`, `auto-commits: false`, `stream: true`, `map-tokens: 1024`)
- [x] `.aider.model.settings.yml`
- [x] `.gitignore` excludes `.env`, `.env.*`, `.aider.*.history`, `.aider.tags.cache.v*`
- [x] API keys moved to `~/.env` / `~/.aider.env` (chmod 600), removed from `~/.zshrc`
- [x] `OLLAMA_API_BASE=http://100.108.163.6:11434`

## Acceptance Criteria
- [x] Aider edits files and produces diff without auto-commit.
- [x] No secrets or caches in repo.
- [x] Merged to `main` (`7057e58..9051849`).