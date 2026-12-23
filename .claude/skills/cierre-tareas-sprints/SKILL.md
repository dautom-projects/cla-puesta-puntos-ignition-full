---
name: cierre-tareas-sprints
description: Cierra una tarea de Zoho Sprints de CLA/PAPOS (comentario de entrega, Testing y Done) y deja el espejo en Obsidian y el handoff. Úsala cuando pidan cerrar, pasar a done o entregar una tarea.
---

# Cierre de tareas en Zoho Sprints (Dautom)

Cierra un item de Zoho Sprints con su comentario de entrega y deja el mismo cierre reflejado en Obsidian y en el handoff del PM, con pocas llamadas.

## 1. Constantes

- teamId: `696639753` · proyecto CLA: `61978000001248272`. No cerrar nada en otro proyecto.
- Status CLA: To do `61978000000002613` · In progress `…2615` · Testing `61978000000297041` · Done `…2621` (no hay Stuck ni To be tested)
- Headers de las llamadas: `x-za-ui-version: v2`, `X-convert-response: "true"`
- `moduleId` de comentarios (módulo «Item» del workspace): `61978000000002009`
- Usuarios (userId/ZUID): tabla de la skill `zoho-sprints-pm`. No inventar IDs.
- Vault Notas CLA: `…/Shared drives/CLA/Notas CLA`. Handoff: `docs/agent_handoff.md` del repo de PAPOS. Índice de tareas: `docs/project_management.md`. En CLA no hay historial de proyectos en el vault.

## 2. Flujo

1. **Ubicar la tarea** sin listar el proyecto: `GetSprints` con `searchvalue` (p. ej. `"Pq25"`, `range` 5) → sprintId. `Acompañamiento Sesiones` existe dos veces: usa el activo (`61978000002032152`) salvo que digan otra cosa. Luego `GetItems` en ese sprint con `searchby: "id"`, `searchvalue: <número del item, sin la I>` y `range` 5 → itemId, estado y responsable. Si el usuario dio el nombre y no el número, busca por nombre.
2. **Comentario de entrega** (si hay entrega): una o dos frases con el resultado y dónde quedó el entregable. Para archivos en Drive, la ruta empieza en `Shared drives/...`, nunca la ruta local del Mac.
3. **Publicar el comentario** con `AddItemComment`: `moduleId` = `61978000000002009` (módulo Item), `itemId` del paso 1, `action: "addnotes"`, `name` = el comentario. La respuesta trae el `notesId`.
4. **Mover el estado** con `UpdateItem` (`statusid`), en este orden: Testing y luego Done. Así queda la traza de revisión en el historial del item.
5. **Verificar** con un `GetItems` acotado (mismo `searchby`) que el estado es Done y que el comentario existe.
6. **Obsidian**: la nota está en `2026-05-20 - CLA - Puesta Puntos/<carpeta del sprint>/I<itemNo> - <nombre>.md` (ver `obsidian-sprint-notes`; las tareas anteriores no tienen nota). Cambia `Status:` del frontmatter a `Done` y agrega al final:
   ```
   ## Cierre
   - Fecha: AAAA-MM-DD
   - Comentario: <el mismo de Sprints>
   - Entregable: <ruta Shared drives/... o enlace>
   ```
   Si la nota no existe, avísalo y no la crees sin preguntar.
7. **Handoff**: si `docs/agent_handoff.md` menciona la tarea como abierta, propón el cambio y aplícalo con el sí del usuario, sin commit. Si la tarea tiene spec en `docs/tasks/` (campo `Tracking`), avisa si su estado en `docs/project_management.md` no coincide; ese estado lo cambia el PM con `/pm`. Done en Zoho no significa que esté en producción.

## 3. Reglas

- Cierra solo lo que el usuario pidió, nada más del sprint.
- Si el item es de otra persona, dilo en la respuesta.
- Si el item parece un contenedor de horas (descripción o nota con «Registro del tiempo invertido…»), avisa antes de cerrarlo: un item en Done deja de recibir horas.
- Responde en dos líneas: qué se cerró (código, nombre, estado final) y dónde quedó el comentario.

## 4. Quirks

- `UpdateItem`/`MoveItem` pueden devolver HTTP 7500 aunque funcionen: no reintentes a ciegas, verifica con el `GetItems` acotado.
- `GetItems` con `searchby: "id"` busca por número de item dentro del sprint indicado; `itemId`/`itemNo` como valor de `searchby` dan error 7600.
- Un `GetSprints` o `GetItems` sin filtro puede pesar miles de tokens: filtra siempre.
- `moduleId` no es el sprintId, ni el itemId, ni el projectId (todos dan 7404 «Module ID not found»). Es el id del módulo «Item» que devuelve `GetModules` (conector nativo); es fijo para el workspace.
- Error 7401 («Unauthorized access») significa que el usuario no tiene permiso para esa operación en Zoho: no lo reintentes con otro conector; avisa.
