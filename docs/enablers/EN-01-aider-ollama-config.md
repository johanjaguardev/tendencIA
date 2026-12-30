---
id: EN-01
type: enabler
branch: hu/en-01-aider-ollama-config
status: in-review
labels: [enabler]
---

# EN-01 · Configurar Aider con Ollama (qwen2.5:7b) y fallbacks gratis

## Alcance
- Configurar `.aider.conf.yml` y `.aider.model.settings.yml` apuntando a `qwen2.5:7b` (`100.108.163.6:11434`) con fallbacks gratuitos.
- Mantener `auto-commits: false` y excluir `.env`, historiales y cachés de Aider.

## Criterios de cierre
- `git status` limpio (sin `.env` ni `.aider.tags.cache.v4/`).
- PR mergeado a `main` y reflejado en la sincronización de `Enablers-y-HU.md`.
