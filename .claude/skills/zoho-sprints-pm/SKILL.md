---
name: "zoho-sprints-pm"
description: "Crear epics, sprints e items en Zoho Sprints (Dautom) de CLA/PAPOS con la nomenclatura Epic XX y sprints por paquete de horas, y con el mínimo de llamadas y tokens. Úsala al planificar o crear estructura de un proyecto."
---

# Zoho Sprints PM (Dautom)

Crea y organiza epics, sprints e items siguiendo el estándar Dautom, gastando pocos tokens. Proyecto: CLA, el de PAPOS (`61978000001248272`). Esta copia es solo para CLA: no crear nada en el proyecto de otro cliente.

## 1. Constantes

- teamId (workspace): `696639753`
- Headers de casi todas las llamadas: `x-za-ui-version: v2`, `X-convert-response: "true"` (en `getItemTypes`/`getItemStatus`: `x-convert-response: true`).
- Un proyecto = un cliente. Todo se crea dentro del projectId del cliente.
- IDs de CLA (reutilizar, no volver a consultar):
  - Item type Task `61978000001248314` · Story `…1248312` · Bug `…1248316`
  - Prioridad High `61978000001248310` · Medium `…1248308` · Low `…1248306` · None `…1248304`
  - Status: To do `61978000000002613` · In progress `…2615` · Testing `61978000000297041` · Done `…2621` (no hay Stuck ni To be tested)
  - Epics: Epic 01 `61978000001252003` · Epic 02 `61978000001252002`
- **Usuarios activos** (IDs de Sprints, iguales en todos los proyectos del workspace). Úsalos en `owner`, `scrummaster`, `users` y `newusers`; no los vuelvas a buscar:

| Persona | userId (Sprints) | ZUID (Zoho/Cliq) |
|---|---|---|
| Iván Hernández | `61978000000002003` | `24586335` |
| Natalia Duarte | `61978000000003867` | `24584856` |
| Gilbert Delgado | `61978000000708138` | `853243174` |
| Sebastián Muñoz (Vasquez) | `61978000000283021` | `775179549` |
| Norbey Infante | `61978000000708158` | `853243186` |
| William Mejía | `61978000000294403` | `778757758` |
| Cristian Rugeles | `61978000001041109` | `870419305` |
| Jahir Pérez | `61978000001922085` | `941481952` |
| Gerson Sánchez | `61978000001544021` | `893856557` |
| Juana Valentina Medina | `61978000001739274` | `927315891` |
| Andrés Galvis | `61978000001738197` | `927315877` |

  - En Sprints casi siempre se usa el **userId**; el ZUID es el id de la cuenta Zoho (sirve para Cliq y para cruzar con otras apps).
  - También existen en el workspace, pero no son del equipo activo principal: Vanessa Figueroa `61978000001755720`, Juliam Diaz `61978000000708148`, Pablo `61978000000004525`.
  - Si la persona no está en la tabla, no inventes el id: consúltalo una vez (por ejemplo `GetSprints` o `GetProjects` de un proyecto donde participe devuelven `userDisplayName` con nombre→id) y avisa para añadirla aquí. `GetWorkspaceUsers` hoy falla con «Invalid oauthscope».
- Otro proyecto: los IDs de type/prioridad/status son por proyecto. Consultarlos UNA vez (`getItemTypes`, `GetProjectPriorities`, `getItemStatus`, range 10) y reusarlos en toda la sesión.

## 2. Nomenclatura

### Epic: `Epic XX - Nombre`
- XX = índice del epic = índice del proyecto/línea de trabajo, 2 dígitos. Guion simple con espacios.
- No confundir con `epicNo` que devuelve Zoho (consecutivo interno). Siempre usar el XX del nombre.
- Epics de CLA: `Epic 01 - Transversales` y `Epic 02 - Diseño y Desarrollo`.
- Cuando un epic agota su capacidad contratada, se crea el espejo con el siguiente XX y se migran las horas con un sprint nuevo; no se reutiliza.
- Campos al crear: `name`, `owner`, `color` (hex), `desc` corta. Mantener el color del epic de la misma línea (CLA: Transversales `#ff90c2`, Diseño y Desarrollo `#967bdc`).

### Sprint: `PqNNHr - MM/DD/AAAA`
- Un sprint = un paquete de horas contratado. NN = horas del paquete; la fecha es la de inicio del paquete (mes/día/año). Ejemplo real: `Pq25Hr - 07/15/2026`.
- Decidido por el usuario el 2026-12-23: CLA **no usa** el formato `SXXYY` del estándar Dautom. No proponerlo.
- Las horas y la fecha del paquete las da el usuario; si faltan, preguntarlas. No suponerlas.
- El trabajo de acompañamiento va en `Acompañamiento Sesiones`, que existe dos veces: `61978000002032152` (activo) y `61978000001267609` (completado). Usar el activo.
- No renombrar los sprints que ya existen (`Pq50hr-Sesiones desarrollo` se queda así).

### Item
- Nombre libre con prefijo del tracker de origen: `FO10-0601 - Ajustes de producción`, `BUG-001 - Acceso`. Formato: `<código> - <descripción corta>`, donde el código es el del formulario (`EA11-1501`) o el ID de la tarea en el repo (`docs/project_management.md` §3). Hay items viejos solo con el código, o `Sesion No. 18`: se dejan como están.
- Por defecto: tipo Task, prioridad High, sin asignado, salvo que el usuario diga otra cosa.
- Subtareas/checklist: `CreateSubItem` (itemId = padre).

## 3. Reglas del dueño

Quien invoca la skill es el dueño de lo que se crea: su userId va como `scrummaster` y en `users` de los sprints, y como `owner` del epic. Resuelve su userId por el nombre con la tabla de la sección 1; si la persona no está, pregúntalo una vez. No asumir a otra persona. Para asignar items a alguien por su nombre, usa también esa tabla.

## 4. Flujo optimizado (pocos tokens)

1. **Plan antes de escribir.** Siempre mostrar una tabla corta (epic / sprint / item → nombre, fechas, dueño, IDs) y esperar confirmación del usuario. No crear nada sin ella.
2. **Descubrir lo mínimo.** Nunca listar todos los sprints/epics/items del proyecto (una sola respuesta de `GetSprints` sin filtro puede pesar ~10k tokens):
   - Epics: `GetEpics` con `searchvalue: "Epic 02"`, `viewtype: 0`, `range: 5`.
   - Sprints de un epic: parte del nombre en `searchvalue` (p. ej. `"Pq25"`), `type: "[1,2]"` (upcoming + activos), `range: 20`. Sirve también para evitar duplicados.
   - Items: `GetItems` con `searchby`/`searchvalue` y `range` pequeño (5-10); solo pedir más páginas si hace falta.
3. **Crear en este orden:** epic → sprint → items. Capturar el ID de la respuesta de cada creación y no volver a consultarlo.
4. **Paralelizar.** Las creaciones independientes (varios items de un mismo sprint, varios sprints) van en un mismo bloque de llamadas.
5. **Verificar una vez al final** con una consulta acotada (conteo o `GetItems` con searchvalue), no tras cada llamada.

## 5. Llamadas clave

- `CreateEpic`: body `{name, owner, color, desc}`. Devuelve `epicId` y epicNo.
- `CreateSprint`: query `{name, startdate, enddate, scrummaster, users, description}`. Fechas ISO; en Colombia (UTC-5) el inicio local 00:00 es `T05:00:00.000Z` y el fin del día es `T04:59:59.999Z` del día siguiente. Los sprints nacen `upcoming` (type 1): llamar `StartSprint` solo si el usuario quiere activarlo ya.
- `CreateItem`: path con `sprintId`; query `{name, projitemtypeid, projpriorityid, epicid, users, description, point}`. **Pasar siempre `epicid`**: es el único vínculo real sprint↔epic (Zoho no asocia sprints a epics directamente; `GetEpicAssociatedSprints` se deriva de los items).
- Items ya existentes a un epic: `AssociateItemsWithEpic` (usa sprintId, `epicid`, `rootitemidarr`).
- Cambios: `UpdateItem` (statusid, newusers, epicid), `UpdateSprint`, `UpdateEpic`.

## 6. Quirks conocidos

- `AssociateItemsWithEpic` y `MoveItem` pueden devolver HTTP 7500 aunque funcionen. No reintentar a ciegas: verificar con un `GetItems` acotado.
- No existe borrado de items ni de logs. Para retirar un item duplicado, renombrar con prefijo `[FUSIONADO -> #ID]`.
- Un sprint marcado `active` no implica trabajo real tras su fecha fin; para decidir si está vigente comparar con hoy.
- Los sprints no se asocian a epics al crearlos: si un sprint aparece bajo Epic 02 es porque sus items tienen ese epicid.
- Horas (logs): no es parte de esta skill. Ver el playbook de horas (hours-reporting-playbook) y registrar siempre contra items concretos.

## 7. Ejemplo mínimo

Usuario: "Crea el Epic 03 para CLA con un paquete de 25 horas y 3 tareas".
1. Proponer tabla: `Epic 03 - <Nombre>` · `Pq25Hr - 01/15/2027` · 3 items `<código> - <desc>` (Task, High).
2. Tras confirmar: `CreateEpic` → epicId; `CreateSprint` (scrummaster = quien invoca) → sprintId; 3× `CreateItem` en paralelo con `epicid`.
3. Verificar con `GetItems` (range 5) y reportar IDs creados en una línea.