---
id: EN-06
title: Academic Colombia Skills for MVP Draft
labels: [enabler, docs]
status: todo
assignee: johanjaguardev
due: 2027-01-02
---

## Scope
Integrate Academic Colombia Skills (and NormaDocs if applicable) to generate the internal MVP draft in `docs/sena-drafts/YYYY-MM-DD-mvp-hola-mundo.md` from `docs/legacy/formulario-recoleccion-informacion.md`, always marked `PENDING_INSTRUCTOR_FORMAT`.

## Tasks
- [ ] Load Academic Colombia Skills into the agent
- [ ] Generate `docs/sena-drafts/YYYY-MM-DD-mvp-hola-mundo.md` with academic structure (ICONTEC/APA)
- [ ] Convert to DOCX/PDF with NormaDocs (`-s icontec -f docx`) if tooling available
- [ ] Add `PENDING_INSTRUCTOR_FORMAT` marker
- [ ] Verify no official SENA formats (`F023`, `193/194`, `144`, bitácoras 1–6) and no sensitive data

## Acceptance Criteria
- Draft exists in `docs/sena-drafts/` with `PENDING_INSTRUCTOR_FORMAT`.
- Structured per ICONTEC/APA guidelines.
- No official SENA formats or third-party personal data included.
