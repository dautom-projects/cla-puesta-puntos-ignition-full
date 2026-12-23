# Instrucciones del proyecto

**Mantiene:** el PM · **Última actualización:** 2026-12-23

El manual de operación para cualquier persona o agente que trabaje en PAPO. [`CLAUDE.md`](../CLAUDE.md) trae las convenciones técnicas y se carga solo; este documento dice **cómo se trabaja** y **qué leer**.

## Qué es el proyecto

Formularios digitales de puesta a punto para la planta Clarios, en Ignition Perspective 8.1.19 con SQL Server. Está en producción. Ver [about.md](about.md).

## Qué leer

**Siempre, antes de cualquier trabajo:**

| Documento | Responde |
|---|---|
| [CLAUDE.md](../CLAUDE.md) | Convenciones, rutas y reglas críticas |
| [agent_handoff.md](agent_handoff.md) | En qué va el proyecto |
| [development_workflow.md](development_workflow.md) | Cómo pasa un cambio a producción |
| El spec de la tarea | Qué hay que hacer |

**Según el tema:**

| Si tocas… | Lee |
|---|---|
| Alcance o comportamiento | [papo_requirements.md](papo_requirements.md), [functional_spec.md](functional_spec.md) |
| Una pantalla | Su [wireframe](wireframes/README.md), [ESTANDAR_DISENO.md](../.claude/docs/ESTANDAR_DISENO.md) |
| Un formulario | [form_catalog.md](form_catalog.md), [PROCEDIMIENTO_ESTANDARIZACION_V3.md](../.claude/docs/PROCEDIMIENTO_ESTANDARIZACION_V3.md), [OBJETOS_ESTANDAR.md](../.claude/docs/OBJETOS_ESTANDAR.md) |
| Un `view.json` | [Reglas de edición](../.claude/rules/view-json-editing.md), [wrappers](../.claude/rules/papo-core-wrappers.md) |
| `papo_core` | [architecture.md](architecture.md), [USAGE.md](../.claude/docs/USAGE.md), [reglas de Jython](../.claude/rules/ignition-jython.md) |
| La base | [db_schema.md](db_schema.md) |
| Algo que comparten varias piezas | [contract-sync.md](contract-sync.md) |
| Un error | [bug_log.md](bug_log.md), [backlog técnico](../.claude/docs/BACKLOG.md) |
| Despliegue | [devops_pipeline.md](devops_pipeline.md), [DESPLIEGUE_ESTANDAR.md](../.claude/docs/DESPLIEGUE_ESTANDAR.md) |
| El entorno local | [infrastructure/README.md](../infrastructure/README.md) |
| El porqué de algo | [decision-log.md](decision-log.md) |

**Dónde va cada dato:** `docs/` guarda el contexto y el proceso; `.claude/docs/` el detalle técnico. Un dato vive en un solo lugar y el otro lo enlaza.

## Las skills y este documento

`/pm`, `/dev` y `/qa` son las del estándar de Dautom, con las referencias cambiadas a PAPOS (DEC-012). **Su procedimiento no se edita.** Lo propio de este proyecto va aquí; en estos puntos manda este documento:

| La skill dice | En PAPOS |
|---|---|
| Specs, documentos y reportes en inglés | **En español** (DEC-011). Los títulos de sección que buscan las skills quedan en inglés |
| "Push the branch at once" al reclamar un ID | Se pide el sí del líder antes de ese push |
| Pull/Merge Request | Pull Request en GitHub |
| DEV bench | El gateway local `PAPOS`. Su estado: [agent_handoff.md](agent_handoff.md), "DEV bench state" |
| `papo_db` | El nombre de la conexión de Ignition y de la base de producción. En local, esa conexión apunta a `cla-db-papo` |
| `/inspect-view`, `/ignition-graph`, `/gitflow-promote` | Las del plugin de Dautom. No están en el repo |
| Escaneo del gateway, hooks `ignition-cc-sync` | El gateway relee la carpeta cada 10 segundos. El timer `claude-code-sync` no funciona en 8.1.19 |

`/qa` prueba la aplicación andando. `papo-qa` es otra cosa: compara archivos, y la corre el Dev como compuerta.

## Reglas que no se negocian

Los números son los del estándar, porque las skills los citan ("Rule 12", "Rule 18").

1. **Leer antes de escribir.** El código y los documentos, no la memoria. El Designer escribe en la misma carpeta.
2. **Primero el spec.** Toda tarea tiene su archivo antes de que corra el Dev. La excepción es `/bug`.
3. **Índice y bug log al día.** Una fila por tarea durante toda su vida.
4. **Todo spec termina en Dev Instructions:** rama, resumen y restricciones.
5. **El líder recibe el comando exacto** para abrir al Dev o a QA en otra terminal.
6. **El reporte va en los archivos.** Lo que solo quedó en el chat no existe.
7. **Se verifica leyendo los archivos que cambiaron,** no el resumen del Dev.
8. **Se registra lo que se construyó,** no lo que se planeó.
9. **Revisar primero lo entregado y el bug log.** Mucho de lo que "falta" ya existe.
10. **Ante la duda, preguntar.** El líder decide el producto.
11. **Los contratos se mueven en el mismo commit.** Ver [contract-sync.md](contract-sync.md).
12. **Lo que corre es lo que se acaba de construir.** Antes de probar: rama, commit y que la pantalla muestre el cambio.
13. **El PM edita los documentos él mismo.** No le pasa un script al líder.
14. **El cierre se hace en un solo turno.**
15. **Ningún secreto en el repo.** Se dice dónde está, no cuánto vale.
16. **Nada irreversible ni que salga del equipo sin el sí del líder.**
17. **Al líder se le habla claro y en español.**
18. **Todo entra por su rama y un PR.** Sin atribución a herramientas de IA en commits ni PR.

## Restricciones propias de PAPO

- **Lo que se guarda no cambia** sin que el spec lo pida.
- **Producción la toca el líder.** Los agentes entregan el archivo y la consulta para comprobarlo.
- **No se cambia a `develop`, `testing` o `main`** en esta carpeta: el gateway corre lo que haya aquí.
- **`view.json` se edita por partes,** con respaldo, y se valida. Nunca con `json.dump`.
- **`custom.item` se conserva.** `custom.item_dev` significa "apagado a propósito": no se borra.
- **El desplegable de supervisores y `ClariosAD` no se tocan.** En local sale vacío y es normal.
- **Ningún formulario se salta ni se borra** sin decisión del líder.
- **Lo raro se reporta, no se corrige de paso.** Un ítem de otro PAPO, por ejemplo, no es un error.
- **SQL y preguntas solo en ASCII** (DEC-008).
- **Al probar:** el inicio de sesión tiene dos pasos; la contraseña se escribe solo cuando aparece su campo. Los datos se crean guardando formularios, no con SQL, y los ciclos abiertos se cierran al terminar.
- **En local no se puede probar** el directorio de Clarios, los tags de planta ni el Timer de revisión. Se reporta como no cubierto, no como falla.

## Cómo se ve una buena sesión

1. Lee el estado y dice en qué va, en pocas líneas.
2. Confirma rama y spec antes de escribir.
3. Hace lo que dice el spec, completo y nada más.
4. Corre las compuertas y pega el resultado.
5. Deja el reporte en el archivo, no solo en el chat.
6. Dice qué quedó sin comprobar.

## Cómo se ve una mala

- Programar sin spec algo que cambia firmas o datos.
- Dar por bueno el reporte de otro sin leer los archivos.
- Corregir un error por intuición, sin mirar el log ni la base.
- Decir "listo" sin haberlo visto en pantalla.
