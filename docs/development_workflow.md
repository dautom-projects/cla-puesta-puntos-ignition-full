# Workflow de desarrollo

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Cómo pasa un pedido de idea a producción. Las compuertas técnicas están en [devops_pipeline.md](devops_pipeline.md); el formato de las tareas, en [project_management.md](project_management.md).

## 1. El ciclo de una tarea

```
 0. PM reclama el ID y corta la rama  → <tipo>/<ID>-<slug> desde origin/develop
 1. PM escribe el spec                → docs/tasks/task_<ID>_<slug>.md
 2. Líder aprueba                     → con wireframe si hay cambio visible
 3. Líder abre al Dev                 → claude "/dev docs/tasks/task_<ID>_<slug>.md"
 4. Dev construye y corre compuertas
 5. Dev reporta                       → Dev Report + Dev status
 6. PM verifica leyendo el código     → PM Verification
 7. QA prueba, si aplica              → QA scope → QA Report (§1a)
 8. Líder prueba
 9. PM cierra                         → índice, bug log, entregado y estado, en un turno
10. Zip con bitácora → el líder lo carga en producción
11. "Está en producción"              → la rama sube a develop, testing y main
```

El paso 6 manda sobre el 7 y el 9: QA no prueba código que el PM no verificó. Si la verificación falla, el PM escribe `<ID>-fix1` en la misma rama; no lo arregla él.

Cada rol es una sesión distinta de Claude Code. No comparten chat: **los archivos son el canal**.

### 1a. El paso de QA

El orden es PM → Dev → PM → **QA** → PM. El PM decide en el encabezado del spec, y el líder puede cambiarlo:

- **`**QA:** yes`** si cambia una pantalla, el flujo del operario o lo que se guarda o se muestra.
- **`**QA:** no — <razón>`** si son solo documentos o un cambio pequeño ya cubierto por la evidencia del Dev.

El PM escribe `## QA scope`: rama y commit, cada prueba con su formulario y resultado esperado, y qué no se prueba. Mientras QA trabaja, nadie edita la carpeta.

| Hallazgo de QA | Va a |
|---|---|
| Rompe un criterio o es un defecto nuevo de la tarea | `<ID>-fixN` → Dev → PM → `## QA scope — run N`, solo con lo que cambió |
| Es real pero anterior a la tarea | [backlog.md](backlog.md) o [bug_log.md](bug_log.md) |
| No es defecto o se acepta | Su razón, en el spec |
| ⛔ Bloqueado o sin cubrir | El PM lo destraba, o le dice al líder qué queda sin probar |

### 1b. Cuándo basta `/bug`

| | **Corrección** | **Tarea** |
|---|---|---|
| Para | Un error puntual, de uno o pocos recursos y sin decisiones pendientes | Todo lo demás |
| Cómo | `/bug <descripción>` | El ciclo de arriba |
| Deja | Commit `fix:`, fila en el inventario y en el bug log | Spec con sus reportes, más lo anterior |

**Es tarea, no corrección,** si cumple una de estas: cambia lo que se guarda, toca una firma o un proceso automático, necesita SQL, cambia una pantalla de forma visible o afecta más de cinco formularios.

## 2. Una sola carpeta

El gateway local lee la carpeta del repo y la recarga cada 10 segundos. Consecuencias:

- **Cambiar de rama cambia la aplicación que corre.** No se hace checkout de `develop`, `testing` ni `main` aquí: se consultan con `git show` o `git diff origin/<rama>`.
- **Una sola sesión escribe a la vez.** Mientras QA prueba, nadie edita.
- **El Designer también escribe.** Antes de editar una vista, el líder guarda y cierra lo que tenga abierto; después usa Project → Update Project.

## 3. Ramas

```
feature/<ID>-<slug> ──merge──► develop ──merge──► testing ──squash──► main
bugfix/<ID>-<slug>  ──┘
```

| Rama | Qué contiene |
|---|---|
| `main` | Lo que está en producción |
| `testing` | Lo que va a subir |
| `develop` | Lo terminado |
| `feature/*`, `bugfix/*` | Una tarea. Sale de `origin/develop` |

- Las ramas no se borran.
- Se sube a `main` **cuando el zip ya está en producción**, no antes.
- El paso a `main` es squash. Por eso, antes de la siguiente subida, `main` se integra en `testing` con un PR de sincronización; si no, hay conflictos.

## 4. Commits

De una tarea: `<ID>: <qué cambia>`, hasta 72 caracteres. De un `/bug`: `fix: <resumen>`. Sin atribución a herramientas de IA.

- Uno por formulario, familia o tema.
- Se agregan los archivos por nombre. Nunca `git add -A`: la carpeta puede tener trabajo de otra sesión o del Designer.
- No se commitea con un piloto intercambiado (`pilot_swap.py off --all` primero).
- Se hace commit cuando el líder lo pide o el spec lo dice.

## 5. Pull request

```
## Qué cambia
## Qué nota el usuario
## Cómo se verificó
## Despliegue (orden, SQL, pasos a mano)
```

Sin firmas ni atribuciones a herramientas de IA. Quien une el PR confirma después que los commits llegaron al destino.

## 6. Entregas

1. El zip lleva **solo lo que cambió la rama** respecto de lo que corre en producción, con las rutas de `cla-project/`.
2. En la raíz va un `README.md`: la bitácora. Dice qué cambió, por qué, el orden de despliegue, el SQL y los pasos a mano. Queda copia en `.claude/docs/bitacoras/`.
3. Un zip no borra archivos: lo eliminado se avisa aparte.
4. El líder lo carga y avisa. Ese aviso autoriza subir la rama hasta `main`.
5. Se actualiza el [CHANGELOG](../CHANGELOG.md).

## 7. Lo que ningún apuro cambia

- Lo que se guarda no cambia sin que el spec lo diga.
- Nadie aprueba su propio trabajo: quien construye no verifica.
- Producción la toca el líder.
- Un formulario no se salta ni se borra sin decisión del líder.
