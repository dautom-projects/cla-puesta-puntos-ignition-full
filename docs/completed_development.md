# Desarrollo entregado

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Más reciente primero. Se revisa antes de escribir un spec, para no construir lo que ya existe. El detalle por recurso está en [DEPLOY_INVENTORY.md](../.claude/docs/DEPLOY_INVENTORY.md).

> Lo anterior a DOC-001 no tenía ID de tarea. Se identifica por su PR en `dautom-projects/cla-puesta-puntos-ignition-full`.

| Fecha en `develop` | PR | Qué se entregó | En `main` |
|---|:-:|---|---|
| 2026-12-02 | 14 | Revisión automática en el gateway y ajustes de FO10-0601, TE11-0601 y GR10-0501. [Bitácora](../.claude/docs/bitacoras/feature-ajustes-fo10-0601-te11-0601-gr10-0501.md) | 2026-12-02 |
| 2026-12-02 | 13 | Ajustes de producción de FO10-0601 y TE11-0601 | 2026-12-02 |
| 2026-11-30 | 12 | Los datos se actualizan al reabrir un formulario | 2026-12-02 |
| 2026-11-27 | 11 | Indicador de señal en el encabezado | 2026-12-02 |
| 2026-11-27 | 10 | Modo tablet | 2026-12-02 |
| 2026-11-27 | 9 | FO10: la referencia se elige de una lista | 2026-12-02 |
| 2026-11-13 | 5 | Estandarización de formularios, reportes con `build()` y correcciones | 2026-11-13 |
| 2025-10-24 | 1 y 2 | Primera versión: digitalización, reportes y vistas | 2025-10-24 |

## Lo que ya existe y suele pedirse de nuevo

| Si piden… | Ya está en… |
|---|---|
| Precargar el último valor del mismo formulario | `papo_core.ui.prefillLast` |
| Pasar respuestas de un registro a otro | `papo_core.ui.carryOver` |
| Pintar un valor fuera de rango | `papo_core.items.getRangeColor` y `Objects/NumericField` |
| Sumar un ítem en todo el ciclo | `papo_core.items.getCycleSum` |
| Leer el texto de una pregunta desde la base | `papo_core.items.getQuestionText` |
| Una grilla mensual en el PDF | `papo_core.report.monthGrid` |
| Saber el turno | `papo_core.ui.getShift` |
| Respaldar o restaurar tablas | `db.bk` y `db.restore` |
| Saber qué se rompe si cambio algo | Skill `ignition-graph` |

## Plantilla

```
### {ID} — {qué se entregó}

- **Fecha:** · **Spec:** · **Rama / PR:** · **Commit:** · **Entrega:** · **Probó el líder:** sí / no
- **Qué se construyó:** · **Archivos:** · **Desvíos del spec:** · **Qué nota el usuario:**
```
