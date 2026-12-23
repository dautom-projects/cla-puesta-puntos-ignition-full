# Gestión del proyecto

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Quién hace qué, cómo se escribe una tarea y en qué va cada una. El recorrido completo está en [development_workflow.md](development_workflow.md).

## 1. Roles

| Rol | Quién | Hace | No hace |
|---|---|---|---|
| **Líder** | Persona de Dautom | Decide alcance y prioridad, prueba, despliega a producción | — |
| **PM** | Claude Code, `/pm` | Escribe specs, mantiene `docs/`, verifica leyendo el código | Código |
| **Dev** | Claude Code, `/dev` | Construye un spec en su rama y reporta en archivos | Decidir alcance, aprobar |
| **QA** | Claude Code, `/qa` | Prueba en pantalla, base y PDF, con evidencia | Código, commits |
| **Clarios** | Cliente | Pide, valida y define rangos y nombres oficiales | — |

La planeación con el cliente (sprints, horas) va en Zoho Sprints. Este archivo guarda el detalle técnico; si los dos dicen algo distinto sobre el estado, se corrige aquí.

## 2. Estados

El recorrido está en [development_workflow.md](development_workflow.md) §1. Los nombres son los que usan las skills:

| Estado | Significa |
|---|---|
| 📌 Started | ID reclamado, spec sin escribir |
| 📝 Specced | Spec listo |
| 🔨 In progress (Dev) | En construcción |
| 🔍 Awaiting PM verify | El Dev entregó |
| 🔎 In QA | QA probando |
| 🧪 Awaiting lead test | Falta la prueba del líder |
| 🔀 In PR | PR abierto |
| ✅ Complete | En `develop` |
| 🚀 Released | En producción y en `main` |
| ⛔ Blocked · 🗄️ Superseded | Bloqueada · Descartada |

## 3. Identificador

`<ÁREA>-NNN`, con número corrido por área. No se reutiliza. Un arreglo de una tarea es `<ID>-fix1`; una parte de una tarea grande, `<ID>-S1`.

| Área | Para |
|---|---|
| `FORM` | Formularios `Form_*` y objetos |
| `SIGN` | Firmas y procesos automáticos |
| `REP` | Reportes PDF |
| `GES` | Gestión y Seguimiento General |
| `ANA` | Tendencias y análisis |
| `ADM` | Administración y editor de formularios |
| `UI` | Overview, encabezado, menú, estilo |
| `DB` | Cambios en la base. Siempre aparte |
| `INF` | Gateway, despliegue, CI |
| `BUG` | Errores que no son de una tarea en curso |
| `DOC` | Documentación |

**Rama:** `feature/<ID>-<slug>` o `bugfix/<ID>-<slug>` · **Spec:** `docs/tasks/task_<ID>_<slug>.md`

**Reclamar un ID (Claiming an ID):**

1. `git fetch origin`. El siguiente número es el más alto del índice de `origin/develop` o de las ramas remotas, más uno.
2. Avisar al líder y cortar la rama desde `origin/develop`, sin pasar por `develop`: `git switch -c <rama> origin/develop`. El gateway recarga la carpeta.
3. Agregar la fila 📌 Started, hacer commit `<ID>: claim the task ID` y subir la rama **con el sí del líder**.
4. Si el push se rechaza o el ID ya existe, tomar el siguiente número.

## 4. El spec (Task Spec Format)

Plantilla en [tasks/_template.md](tasks/_template.md). **Los títulos de sección van en inglés porque las skills los buscan por nombre;** el contenido, en español. Un buen spec:

- Dice **qué** y **por qué**; el cómo solo cuando importa.
- Nombra lo que ya existe y no se debe rehacer.
- Tiene criterios que otra persona puede comprobar sin preguntar.
- Lista los archivos por tocar. Si el Dev necesita otro, lo reporta.
- No le deja al Dev una decisión de arquitectura.
- **Un cambio en la base es su propia tarea `DB-NNN`,** y va antes que la que la usa.

## 5. Verificación del PM

1. Lee cada archivo que cambió (`git diff`), no solo el reporte.
2. Marca cada criterio como cumplido o no, con la línea que lo demuestra.
3. Revisa la tabla de [contract-sync.md](contract-sync.md).
4. Corre de nuevo al menos una compuerta.
5. Escribe el resultado en `## PM Verification`.

## 6. Cierre

En un mismo turno: fila en el índice, [completed_development.md](completed_development.md), [bug_log.md](bug_log.md) si aplica, [agent_handoff.md](agent_handoff.md), [CHANGELOG](../CHANGELOG.md) si el usuario lo nota, y el spec a `docs/tasks/_archive/` cuando esté en producción.

## 7. Índice de tareas

| ID | Resumen | Spec | Rama | PR | Estado | Probó el líder |
|---|---|---|---|---|---|---|
| DOC-001 | Documentación base y roles PM, Dev y QA | [spec](tasks/task_DOC-001_documentacion-base.md) | `feature/DOC-001-documentacion-base` | — | 🔀 In PR | Pendiente |

## 8. Fallas comunes

| Falla | Cómo evitarla |
|---|---|
| Un campo se ve bien pero no se guarda | Comprobar el registro en la base, no la pantalla |
| Se prueba una rama que no es | `git branch --show-current` antes de empezar: el gateway corre lo que haya en la carpeta |
| El Designer pisa un cambio | Cerrar la vista en el Designer antes de editar el archivo |
| Se corrige algo "de paso" | Se reporta y se decide aparte |
| La entrega funciona en local y no en planta | Marcar en el spec lo que depende de `ClariosAD`, tags o IP |
| Falta un paso a mano | La bitácora tiene su sección; si no hay, dice "ninguno" |
