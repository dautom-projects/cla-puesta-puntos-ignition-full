# DOC-001 — Documentación base y roles PM, Dev y QA

**Status:** 🔀 In PR
**Priority:** P1 · **Effort:** M · **Date:** 2026-12-23
**Branch:** `feature/DOC-001-documentacion-base`
**Depends on:** — · **Bug:** — · **Tracking:** — · **Wireframe:** —
**QA:** no — solo documentos

> Este spec se escribió junto con el trabajo, en una sola sesión, porque los roles nacen con él. Sirve de ejemplo del formato.

## Background
PAPO está en producción, pero su contexto estaba repartido entre el código, `.claude/docs/`, documentos del alcance y la memoria del equipo. El líder pidió el estándar de desarrollo de Dautom: skills, documentos e infraestructura.

## What Already Exists (Do Not Rewrite)
- `CLAUDE.md`, `.claude/rules/` y `.claude/docs/`: convenciones y detalle técnico
- `.claude/skills/papo-lint`, `papo-qa`, `papo-design` y `/bug`

## What to Build
Documentos de contexto en `docs/`, en español; un wireframe por pantalla con su captura; `infrastructure/` para el entorno local; y los roles `/pm`, `/dev` y `/qa`, **los del estándar, con las referencias cambiadas a PAPOS y el mismo procedimiento** (decisión del líder, 2026-12-23).

## Acceptance Criteria
- [x] Existen requisitos, functional spec, historias, wireframes, arquitectura, base de datos, filosofía, workflow, pipeline, gestión y registros
- [x] Cada requisito dice su fuente y su estado; lo no confirmado queda como pregunta
- [x] Una captura real por pantalla a 1920x1080
- [x] `cla-project/` no cambia
- [x] Todos los enlaces abren
- [x] Sin claves, IP, nombres ni Global ID reales
- [x] Las tres skills solo nombran cosas de PAPOS y los documentos tienen las secciones que buscan
- [ ] El líder revisó los requisitos ❓ y las prioridades del backlog

## Files to Modify

| Archivo | Cambio |
|---|---|
| `README.md`, `CHANGELOG.md`, `docs/`, `infrastructure/`, `.claude/skills/{pm,dev,qa}/` | Nuevos |
| `CLAUDE.md` | Sección que apunta a `docs/` |
| `.gitignore` | `.env` y `CLAUDE.local.md` |

## Dev Instructions
**Despliegue:** ninguno, no toca la aplicación.
