# Estado actual

**Mantiene:** el PM, salvo los bloques de Dev y QA · **Última actualización:** 2026-12-23

Lo primero que se lee después de las [instrucciones](claude_project_instructions.md). Dice dónde está el proyecto hoy, no cómo se trabaja.

## En qué va

- **Producción:** corre `main` (`d48fba1d`), entregado el 2026-12-02.
- **Rama activa:** `feature/DOC-001-documentacion-base`. Solo documentos, skills y `infrastructure/`; `cla-project/` no cambió.
- **Tarea abierta:** DOC-001, a la espera de la revisión del líder.

## Lo siguiente

1. El líder revisa DOC-001: sobre todo los requisitos marcados ❓ y las prioridades del backlog.
2. Decidir los bugs abiertos: BUG-001 (acceso), BUG-002 y BUG-004 son arreglos cortos.
3. El módulo de administración (US-06) espera aprobación de Clarios.

## Preguntas que esperan respuesta

O-01 a O-07 en [papo_requirements.md](papo_requirements.md#preguntas-abiertas).

## DEV bench state (ambiente local)

| Qué | Estado |
|---|---|
| Gateway | Contenedor `PAPOS`, `http://localhost:8002`. Licencia de prueba: se detiene cada 2 horas |
| Base | `cla-db-papo` en el contenedor `mssql` |
| Datos de prueba | 2026-12-23: un ciclo de `EA11-1101` (estación 44), abierto y firmado por el operario de prueba. Cerrado |
| Limitaciones | Sin `ClariosAD`, sin tags de planta, y sin el Timer de revisión automática |

## Dev status

*(Lo sobrescribe el Dev en cada corrida.)*

| Campo | Valor |
|---|---|
| Tarea | — |
| Spec | — |
| Rama | — |
| Estado | — |
| Fecha | — |
| Resumen | — |
| Commit | — |

## QA status

*(Lo sobrescribe QA en cada corrida.)*

| Campo | Valor |
|---|---|
| Tarea | — |
| Spec | — |
| Rama y commit probados | — |
| Estado | — |
| Fecha | — |
| Resumen | — |
