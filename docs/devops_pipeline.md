# Pipeline DevOps

**Mantiene:** el PM · **Última actualización:** 2026-12-23

**Hoy no hay CI.** Las compuertas se corren a mano y el despliegue es un zip que carga el líder. Este documento describe lo que existe; lo que falta está marcado como propuesta.

## 1. Compuertas locales (Local gates)

Las corre el Dev antes de entregar y pega el resultado en su reporte.

| # | Compuerta | Comando | Cuándo |
|:-:|---|---|---|
| 1 | El JSON es válido | `python3 -c "import json; json.load(open('<view.json>'))"` | Cada `view.json` editado |
| 2 | Convenciones | `python3 .claude/skills/papo-lint/scripts/papo_lint.py --stdout --views "<vista>"` | Cada vista tocada |
| 3 | Mismas respuestas y diseño | `python3 .claude/skills/papo-qa/scripts/papo_qa.py --views "<vista>" --graph` | Cada `Form_*` tocado |
| 4 | Dato guardado | `python3 .claude/skills/papo-qa/scripts/papo_qa.py --compare-db <nuevo> <original>` | Si cambian campos o guardado |
| 5 | SQL solo ASCII | `python3 .claude/skills/papo-qa/scripts/sql_encoding.py plain <archivo.sql>` | Cada `.sql` |
| 6 | Impacto | Skill `ignition-graph` | Si cambia un módulo, un mensaje o una vista embebida |
| 7 | Log del gateway | Sin errores nuevos al abrir y guardar | Siempre |

Una compuerta que falla no se rodea. Si el fallo ya existía, se demuestra con el commit anterior y se anota.

## 2. Qué se despliega y por dónde

| Recurso | Cómo llega a producción |
|---|---|
| Vistas, estilos, reportes, Project Library | Zip con las rutas de `cla-project/` |
| Tema del gateway | A mano: copiar `gateway-themes/` y reiniciar Perspective |
| SQL | El líder lo corre en la base de producción |
| Eventos del gateway (timers, programados) | A mano, en el Designer de producción |
| Tags | A mano. No están en el repo |

**Orden dentro de una entrega:** Project Library → clases de estilo → objetos → tema → SQL → formularios → reportes → pasos a mano. Lo que un recurso llama va antes que él. El detalle está en [DESPLIEGUE_ESTANDAR.md](../.claude/docs/DESPLIEGUE_ESTANDAR.md).

## 3. Configuración que solo existe en producción

No está en el repo. Si el gateway se reconstruye, hay que volver a crearla:

| Qué | Valor |
|---|---|
| Timer `autoReviewOpenForms` | Cada 300000 ms, Fixed Delay: `papo_core.sign.autoReviewOpenForms("papo_db")` |
| Fuente de usuarios `ClariosAD` | La administra Clarios |
| Conexión `papo_db` | Base de producción |
| Tags `[UNS]` e historiador | Exportación de referencia de 2025-10-24 en `.tags/` |

## 4. Revertir

- **Una entrega:** se vuelve a cargar el mismo conjunto de archivos tomado de `main`, que es lo que corría antes.
- **Un formulario:** `git revert` de su commit y un zip con esa vista.
- **SQL:** cada archivo trae su propia reversa.
- **Un timer:** se deshabilita en el Designer.

Antes de cargar una entrega, el líder exporta el proyecto de producción como respaldo.

## 5. Verificación después de desplegar

- [ ] Un formulario del cambio abre, guarda y firma en una estación real
- [ ] El supervisor firma con su usuario de `ClariosAD`
- [ ] El PDF sale desde Gestión
- [ ] El log del gateway no tiene errores nuevos en `papo_core`
- [ ] Si se tocó un proceso automático: revisar la siguiente corrida

## 6. Lo que un agente puede hacer solo

| Acción | ¿Solo? |
|---|---|
| Leer el repo, el log local y la base de pruebas | ✅ |
| Editar en la rama de la tarea y correr compuertas | ✅ |
| Guardar formularios de prueba en la base local | ✅ |
| Commit, push, crear PR | Cuando el líder lo pide |
| Unir PR | Con el visto bueno del líder. El aviso "está en producción" lo da para toda la subida |
| Reiniciar el gateway local | Avisando |
| Producción: base, gateway, tags | ❌ Nunca. Entrega el archivo y la consulta de comprobación |

## 7. Propuesto, sin aprobar

| Mejora | Qué daría |
|---|---|
| GitHub Actions en cada PR: JSON válido, papo-lint, SQL en ASCII, búsqueda de secretos | Las compuertas 1, 2 y 5 dejan de depender de que alguien se acuerde |
| Un script que arme el zip y la bitácora desde la rama | Menos pasos a mano y menos riesgo de olvidar un archivo |
| Llevar el Timer de revisión al repo | Un gateway nuevo quedaría completo |
| Gateway de pruebas con copia de producción | Probar `ClariosAD` y tags antes de desplegar |
