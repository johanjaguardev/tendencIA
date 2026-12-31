---
id: EN-05
title: OpenCode + Ollama Setup
labels: [enabler]
status: todo
assignee: johanjaguardev
due: 2027-01-01
---

## Scope
Install and configure OpenCode connected to remote Ollama (`100.108.163.6:11434`, model `qwen2.5:7b`), keeping free fallbacks only for contingency. Replaces Aider + `ollmcp` + `aider-skills` as the single terminal agent (edits files, MCP, Skills).

## Tasks
- [ ] Install OpenCode (`npm install -g opencode-ai`)
- [ ] Configure `~/.config/opencode/opencode.jsonc` pointing to remote Ollama
- [ ] Verify file read/edit without unwanted auto-commits
- [ ] Verify no secrets (`.env`, keys) exposed to the model
- [ ] Keep fallback keys (Groq/Gemini/OpenRouter :free/DeepSeek) only for contingency

## Acceptance Criteria
- OpenCode reads and edits a repo file using `qwen2.5:7b` via `100.108.163.6:11434`.
- No auto-commits without review.
- No `.env` or secrets in repo or model context.
