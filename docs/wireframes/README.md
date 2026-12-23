# Wireframes — PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Un `.md` por pantalla: qué hace, su árbol de componentes, sus datos y sus estados. La imagen muestra cómo se ve; el `.md` es el contrato. Como la aplicación ya existe, estos wireframes se levantaron de las pantallas reales y sirven de punto de partida para cualquier cambio.

## Índice

| Pantalla | Ruta | Vista | Estado |
|---|---|---|---|
| [Overview](overview.md) | `/` | `Page/Overview_Papos` | 🏁 |
| [Digitalización](digitalizacion.md) | `/nodeID/…/digitalization` | `Page/Digitalizacion_Template` | 🏁 |
| [Autenticación de supervisor](authenticator.md) | popup | `Page/PopUps/Authenticator` | 🏁 |
| [Gestión de formularios](gestion.md) | `/manage` | `Page/Gestion` | 🏁 |
| [Seguimiento General](gestion-gerencia.md) | `/manageAdministration` | `Page/Gestion Gerencia` | 🏁 |
| [Tendencias](tendencias.md) | `/trend` | `Node/MixingDashboard/Mixing Trend/MixingProcessTrend` | 🏁 |
| [Análisis Estadístico](analisis-estadistico.md) | `/cpk` | `Page/CP-pk` | 🏁 |
| Administración de planta y PAPOs | — | — | Sin wireframe (US-06, sin aprobar) |
| Editor de formularios | — | — | Sin wireframe (US-06, sin aprobar) |

**Estados:** ✏️ Borrador · 👀 En revisión del líder · ✅ Aprobado · 🔨 En construcción · 🏁 Construido y coincide

Comunes a todas: [visual-states.md](visual-states.md) (encabezado, menú, colores, avisos). Para una pantalla nueva: [_template.md](_template.md).

## Cómo se tomaron las capturas

- Gateway local, 2026-12-23, a 1920x1080 (tablet a 1280x800), tema `Light`.
- Con usuarios y registros de prueba. La IP del equipo está tapada.
- La marca de agua "Ignition Reporting Module" sale por la licencia de prueba del gateway local.
- El gateway local no tiene datos de planta: Tendencias y Análisis Estadístico salen sin curvas.

## Reglas

1. Un cambio visible se dibuja aquí y lo aprueba el líder **antes** de construirlo.
2. Al terminar, se actualizan la imagen y el `.md` en el mismo commit que la vista.
3. Ninguna captura lleva nombres, Global ID ni IP reales.
