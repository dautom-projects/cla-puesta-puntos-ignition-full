# Historias de usuario

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Una historia por necesidad, con su aceptación a nivel de historia. El comportamiento exacto está en [functional_spec.md](../functional_spec.md); los criterios de una tarea concreta van en su spec, en `docs/tasks/`.

| Archivo | Historias | Funciones | Estado |
|---|---|---|---|
| [US-01 Captura](US-01_captura.md) | Encontrar, llenar y guardar un formulario | FR-001, FR-002 | 🚀 En producción |
| [US-02 Firmas](US-02_firmas.md) | Firma del operario y del supervisor | FR-003, FR-004 | 🚀 En producción |
| [US-03 Automáticos](US-03_automaticos.md) | Cierre de turno y revisión a las 3 horas | FR-005, FR-006 | 🚀 En producción |
| [US-04 Gestión](US-04_gestion.md) | Buscar, ver el PDF y seguir las firmas | FR-007, FR-008, FR-011 | 🚀 En producción |
| [US-05 Análisis](US-05_analisis.md) | Tendencias, Excel, Cpk y Ppk | FR-009, FR-010 | 🚀 En producción |
| [US-06 Administración](US-06_administracion.md) | Crear formularios y configurar la planta sin el Designer | FR-012 | 💡 Propuesta |

US-01 a US-05 describen lo que ya existe: se escribieron en 2026-12 para dar contexto, no para construirlo otra vez.

## Plantilla

```
# US-NN — {tema}

**Funciones:** FR-NNN · **Estado:** 💡 Propuesta | 📝 Aprobada | 🔨 En construcción | 🚀 En producción

## Contexto
{Qué problema resuelve, en 2 a 4 frases.}

## Historias
| Código | Como… | quiero… | para… | Prioridad |

## Aceptación
- **US-NN.1:** *Dado* …, *cuando* …, *entonces* …

## Alcance implícito
| Decisión | En este caso | Va en |

## Conversación
{Lo que se acordó o descubrió con los usuarios, con fecha.}
```
