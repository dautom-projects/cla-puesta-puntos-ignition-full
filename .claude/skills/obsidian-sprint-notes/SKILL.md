---
name: obsidian-sprint-notes
description: Organiza el vault de Obsidian (Notas CLA, proyecto CLA/PAPOS de Dautom) en espejo de Zoho Sprints - una carpeta por sprint y una nota por tarea, más las notas de reunión en Meetings. Úsala junto con zoho-sprints-pm siempre que pidan crear la carpeta de un sprint, crear o ubicar la nota de una tarea (I###), mover o renombrar notas cuando cambia un sprint, generar notas de reuniones, o dejar enlazado Obsidian con Zoho, aunque no mencionen Obsidian explícitamente.
---

# obsidian-sprint-notes

Obsidian es la memoria documental del proyecto y Zoho Sprints es la fuente de verdad de la planificación. Esta skill mantiene los dos alineados: **cada sprint tiene una carpeta y cada nota de trabajo cuelga de una tarea de Zoho**. Trabaja junto a `zoho-sprints-pm`: esa skill crea epics, sprints e items; esta deja su reflejo en el vault.

Adaptada a CLA leyendo el vault real el 2026-12-23. Ese día el vault **no tenía carpetas de sprint ni notas de tarea**; el usuario confirmó una carpeta por sprint dentro del paquete vigente. Se crean de aquí en adelante, sin mover las notas que ya existen. Las reglas marcadas (por confirmar) se ajustan con el usuario en uso.

## 1. Acceso al vault

El vault `Notas CLA` está en el computador del usuario: `$HOME/Library/CloudStorage/GoogleDrive-<correo>/Shared drives/CLA/Notas CLA`. Desde Claude Code en ese computador se accede con el shell local; desde claude.ai, con `mcp__remote-devices__device_bash` (heredocs para escribir; `ls`, `find`, `grep` para buscar) o las herramientas `mcp__remote-devices__obsidian__*` si están cargadas. Editar siempre con comandos que lean el archivo, no re-escribiendo de memoria. No borrar: mover a `archive` o avisar (el borrado requiere permiso).

## 2. Estructura

```
Notas CLA/
├─ 2026-05-20 - CLA - Puesta Puntos/       carpeta del paquete vigente
│   ├─ Documentacion/                      servidores y ambiente
│   ├─ Pruebas SAT/                        notas SAT que ya existen
│   │   ├─ Desarrollo/                     procedimientos de estandarización
│   │   └─ Meetings/                       notas de reunión, todas juntas
│   └─ <Nombre del sprint>/                una carpeta por sprint de Zoho (nuevo)
│       ├─ I### - <código> <descripción>.md    una nota por tarea
│       └─ <I### - código descripción>/        carpeta si la tarea tiene varias notas (sesiones, transcripts)
├─ People/
└─ Templates/
```

- Paquete vigente: `2026-05-20 - CLA - Puesta Puntos`. Lo que hay en `Pruebas SAT/` y `Documentacion/` no se mueve.
- La carpeta del sprint usa **exactamente** el nombre del sprint en Zoho (ver `zoho-sprints-pm`), cambiando `/` por `-` porque no se puede usar en una carpeta: `Pq25Hr - 07/15/2026` → `Pq25Hr - 07-15-2026`. Si el sprint se renombra o una tarea cambia de sprint en Zoho, la carpeta o la nota se mueve para mantener el espejo.
- La documentación técnica de PAPOS (requisitos, specs, wireframes) vive en `docs/` del repo, no en el vault: desde la nota se enlaza, no se copia.

## 3. Nota de tarea

**Nombre del archivo:** `I<número> - <código> - <descripción>.md`, p. ej. `I52 - FU10-0202.md`. `I<número>` es el número del item en Zoho (`I52` = item 52). El código (`FU10-0202`, `EA11-1501`) es el del formulario y suele ser el nombre completo del item; si no hay descripción, se omite. Sin tildes en el nombre del archivo.

**Plantilla** (`Templates/Dautom/Sprint Item.md`), con los campos rellenados desde Zoho:

```markdown
---
Type: Task            # Task | Bug | Story
Date: 2026-08-03      # fecha de creación del item
Item Name: FU10-0202
ID: I52
URL:                  # enlace al item en Zoho Sprints
Assigned to: Gerson Sanchez, Juana Medina
Status: To do         # To do | In Progress | Testing | Done
---
___
**Sprint:** Pq25Hr - 07/15/2026
**Epic:** Epic 02 - Diseño y Desarrollo
**Puntos:** 0

# <Título de la nota>
(contenido)
```

Sacar de Zoho: nombre, número, tipo, asignados, estado, sprint, epic, fecha de creación y puntos (`GetItemDetails` funciona con cualquier sprintId y devuelve el sprint y epic reales). No inventar datos: si falta uno (por ejemplo la URL), dejar el campo vacío.

**Cuando la tarea tiene varias notas** (discovery con sesiones, transcripts, notas por persona): crear una carpeta con el nombre de la tarea dentro del sprint y poner dentro una nota índice más las notas hijas.

Contenido típico por tipo de tarea: cronología de lo hecho, decisiones, pendientes (marcados como PENDIENTE), enlaces a notas de reunión y adjuntos. Una línea de conclusión arriba con `> [!summary]` cuando la nota es técnica y larga.

## 4. Notas de reunión

Van en `2026-05-20 - CLA - Puesta Puntos/Pruebas SAT/Meetings/` (`Meetings/` en el resto de esta skill) con nombre `YYYY-MM-DD - M - <Título>.md`. La que ya existe (`2026-07-15 Sesión No.19.md`) no se renombra. Las notas individuales o derivadas añaden sufijo: iniciales de la persona (`- GD`, `- ND`), `- Transcript`, etc. Tipos: Sesión con Clarios, Weekly Results, Planeación Semanal, Recap, Kickoff, Entrega Documental, Quote.

Una reunión ligada a una tarea (por ejemplo un discovery) tiene su nota principal en `Meetings/` **y** un enlace `[[...]]` desde la nota o carpeta de la tarea. Así se puede llegar desde Zoho hasta la reunión y desde la reunión hasta la tarea.

Para Weekly Results y Planeación Semanal: construir el contenido con lo ocurrido en la semana (logs de Zoho, notas de otras reuniones) y dejar vacías a propósito las secciones de decisiones y responsables si el usuario no ha dado los apuntes.

## 5. Flujos

**Sprint nuevo creado en Zoho** → crear la carpeta con el nombre del sprint en el paquete vigente. Si ya hay tareas, crear sus notas.

**Tarea nueva** → crear `I### - ...md` en la carpeta de su sprint con la plantilla. Obtener el número `I###` de Zoho, no adivinarlo.

**Tarea movida de sprint o renombrada** → mover o renombrar la nota (`mv -n`, verificar que no pisa otra) y actualizar el campo `Sprint` y `Epic` del cuerpo. Buscar enlaces `[[...]]` que apunten al nombre viejo y avisar.

**Buscar dónde va una nota** → primero identificar la tarea (por código o número), luego su sprint, luego la carpeta. Si no hay tarea, preguntar a cuál pertenece o proponer crearla con `zoho-sprints-pm` antes de dejar la nota suelta.

**Registro de horas** → la nota de la tarea puede llevar un resumen de lo trabajado; las horas siguen viviendo en Zoho.

## 6. Reglas de criterio

- Zoho manda: ante un conflicto entre el vault y Zoho, el estado, asignados y sprint son los de Zoho. Corregir la nota, no Zoho, y decirlo.
- Antes de crear algo, buscar si ya existe (`find`/`grep` por el número `I###` o el código).
- Nombres coherentes: usar `I` mayúscula, no ele minúscula.
- Notas que explican algo para el usuario o el equipo: tono directo, técnico, en español, sin relleno.

## 7. Por confirmar con el usuario

- Si cada tarea siempre debe tener nota o solo las que generan contenido.
- Dónde va la nota de tareas sin sprint o de gestión (Reuniones, Sesiones).
- Plantilla de nota de reunión y de carpeta de sprint (índice del sprint con resumen y lista de tareas).
- Si se crean carpetas para los sprints ya completados (`Pq50hr-Sesiones desarrollo`, `Pq25Hr - 07/15/2026`) o solo desde el sprint activo.
- Cómo distinguir las carpetas de los dos sprints `Acompañamiento Sesiones`.
- Si conviene guardar el enlace a Zoho en el campo `URL` y cómo se arma.
