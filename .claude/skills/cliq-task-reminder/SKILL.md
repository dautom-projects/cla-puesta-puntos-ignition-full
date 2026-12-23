---
name: "cliq-task-reminder"
description: "Envía por Zoho Cliq al responsable de una tarea de Sprints de CLA/PAPOS el recordatorio que toca según su estado y su documentación en Obsidian. Úsala cuando pidan recordarle a alguien una tarea."
---

# Recordatorio de tareas por Cliq (Dautom)

Mira el estado de la tarea en Zoho Sprints y su documentación en Obsidian, y le recuerda al responsable el siguiente paso concreto.

## 1. Constantes

- Zoho Sprints: teamId `696639753` · proyecto CLA `61978000001248272` · headers `x-za-ui-version: v2`, `X-convert-response: "true"`.
- Status CLA: To do `61978000000002613` · In progress `…2615` · Testing `61978000000297041` · Done `…2621` (no hay Stuck ni To be tested).
- Personas: userId de Sprints y ZUID (Cliq) en la tabla de `zoho-sprints-pm`. No inventes IDs; si la persona no está, pregunta.
- Jahir Pérez ya no trabaja con Dautom: no le envíes recordatorios; avisa si aparece asignado.
- Conector de Cliq: `mcp-zoho-cliq-ih` (herramientas `ZohoCliq_*`).
- Vault: `…/Shared drives/CLA/Notas CLA`. Handoff: `docs/agent_handoff.md` del repo de PAPOS.

## 2. Flujo

1. **Tarea, estado y responsable**: `GetSprints` con `searchvalue` (parte del nombre del sprint, p. ej. `"Pq25"`) y `GetItems` con `searchby: "id"`, `searchvalue: <número sin la I>`, `range` 5. El ZUID del responsable sale de la tabla.
2. **Documentación**: busca la nota (o carpeta) `I<itemNo> - …` en la carpeta del sprint (ver `obsidian-sprint-notes`). Clasifícala:
   - **Sin documentación**: no hay nota, o es solo la plantilla (frontmatter, líneas `**Sprint:**`/`**Epic:**`/`**Puntos:**` y nada más).
   - **En curso**: hay contenido propio, con pendientes abiertos (`PENDIENTE`, `TODO`, casillas `- [ ]`) o sin conclusión.
   - **Finalizada**: hay resultado o conclusión (sección de resultados, `> [!summary]`, «Cierre», entregable) y no quedan pendientes abiertos.
3. **Elegir el recordatorio**:

| Estado en Sprints | Documentación | Recordatorio |
|---|---|---|
| To do | Sin documentación | Recordarle que tiene asignada la tarea |
| In progress | Sin documentación | Hacer la documentación en Obsidian |
| To do | En curso | Pasarla a In progress |
| To do o In progress | Finalizada | Pasarla a Testing y poner un comentario con lo que se hizo |

   En los casos «sin documentación», añade siempre: «si la documentación ya está en otra parte, pon un comentario en la tarea en Sprints con la referencia (ruta o enlace)».
   In progress con documentación en curso va bien: no envíes nada. Testing o Done: **no reciben recordatorio**, tampoco si están vencidas; díselo al usuario.
4. **Dónde enviar**: en CLA el canal es `#CLA - Workshop` (CHANNEL_ID `O2640843000002769001`, `CHANNEL_UNIQUE_NAME: claworkshop`). Responde en modo normal, **sin threads por sprint**, y no se usa desde marzo de 2025. Miembros al 2026-12-23: Iván, Natalia, Gilbert, Sebastián, Norbey y William; **no están** Juana, Andrés, Gerson ni Juliam. Por eso el destino por defecto es el **mensaje directo** con `ZohoCliq_send_message_to_user`, que pide el **correo** de la persona (no el ZUID): si no lo tienes, pregúntalo. Usa el canal solo si el usuario lo pide y la persona es miembro (`ZohoCliq_list_channel_members`): `ZohoCliq_send_message_to_channel`, mencionándola (`{@ZUID}`). No agregues personas al canal.
5. **Mensaje**: corto, amable, en español, con el código y nombre de la tarea, **un solo pedido** (el de la tabla) y el motivo en una frase (p. ej. «veo la documentación en Obsidian pero la tarea sigue en To do»). **Tarea vencida**: una sola línea con datos directos de la tarea (código, nombre, estado, fecha de vencimiento) y el pedido; no menciones documentación salvo que estés seguro de lo que hay en Obsidian.
6. **Borrador primero**: muestra el mensaje, el caso detectado y el destino; espera el visto bueno salvo que el usuario ya lo haya aprobado (p. ej. pidió enviar recordatorios de vencidos).
7. **Registrar**: si la tarea tiene fila en el handoff, agrega «recordatorio enviado el dd-mm a <persona>».

## 3. Quirks

- Si las herramientas de `mcp-zoho-cliq-ih` no están disponibles, entrega el borrador y dilo.
- La mención solo funciona con el ZUID, no con el userId de Sprints.
- El conector no puede editar ni borrar mensajes: revisa el texto y el destino antes de enviar.
- `ZohoCliq_list_channel_threads` en `#CLA - Workshop` devuelve `operation_not_allowed` (comprobado el 2026-12-23): no lo reintentes.
- Si la clasificación de la documentación es dudosa, dilo en el borrador en vez de adivinar el caso.
- Un recordatorio por tarea y persona: si el canal o el chat ya tiene uno reciente para esa tarea, avisa en vez de repetirlo.