# Registro de decisiones

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Más reciente primero. Una decisión no se borra: si cambia, se marca reemplazada y se escribe otra.

**Costo de revertir:** 🟢 un día · 🟡 una semana · 🔴 rehacer trabajo

> DEC-001 a DEC-010 se escribieron el 2026-12-23 a partir del código, el historial y los acuerdos del proyecto. Donde no hay constancia de las alternativas que se evaluaron, no se inventan.

### DEC-012 — Roles PM, Dev y QA con las skills del estándar de Dautom

- **Fecha:** 2026-12-23 · **Estado:** ✅ Aceptada por el líder · **Costo:** 🟢
- **Contexto:** hasta hoy una misma sesión de Claude Code planeaba, construía y revisaba.
- **Opciones:** escribir skills propias; usar las del estándar.
- **Decisión:** usar las del estándar y cambiar solo las referencias al proyecto: nombres, módulos, rutas, base de datos y ambiente de prueba. **El procedimiento no se edita.** `/bug` se conserva para correcciones puntuales.
- **Consecuencias:** el proceso es el mismo en todos los proyectos. Al actualizar el estándar hay que volver a cambiar las referencias. Los documentos conservan los títulos de sección y números de regla que las skills citan; las diferencias están en [claude_project_instructions.md](claude_project_instructions.md#las-skills-y-este-documento).

### DEC-011 — La documentación vive en el mismo repo y en español

- **Fecha:** 2026-12-23 · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Contexto:** PAPO necesitaba el estándar de desarrollo de Dautom con el código ya construido.
- **Opciones:** repo nuevo con código y documentos; repo solo de documentos; el repo actual.
- **Decisión:** el repo actual, en una rama. Documentos en español; código y nombres técnicos en inglés.
- **Consecuencias:** `.claude/docs/` se queda como detalle técnico y `docs/` como contexto. Cada dato vive en uno solo de los dos y el otro lo enlaza.

### DEC-010 — `main` es producción y recibe squash

- **Fecha:** 2026-11-13; ajustada 2026-12-02 · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Decisión:** feature → develop → testing con merge; testing → main con squash, cuando el zip ya está en producción.
- **Consecuencias:** `main` siempre dice qué corre en planta. Antes de la siguiente subida hay que integrar `main` en `testing`.

### DEC-009 — Cada entrega lleva solo lo que cambió su rama, con bitácora

- **Fecha:** 2026-12-02 · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Contexto:** los zip con el proyecto completo hacían difícil saber qué se estaba desplegando.
- **Decisión:** un zip por rama, con un `README.md` que explica los cambios y el orden.

### DEC-008 — Textos de la base sin tildes ni ñ

- **Fecha:** 2026-11-13 · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Contexto:** las preguntas aparecían con símbolos raros en producción, una y otra vez.
- **Decisión:** `papoitem`, `registertype` y todos los `.sql` van solo en ASCII.
- **Consecuencias:** se pierde ortografía; ningún programa puede volver a dañar los textos.

### DEC-007 — Un PC por estación

- **Fecha:** 2026 · **Estado:** ✅ Aceptada · **Costo:** 🟡
- **Decisión:** no se diseña para dos sesiones llenando el mismo formulario a la vez.
- **Consecuencias:** no hay bloqueos ni avisos de concurrencia. Si llegan tablets que compartan estación, hay que volver a mirarla.

### DEC-006 — El cierre y la revisión corren en el gateway

- **Fecha:** 2026-12-02 (revisión) · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Contexto:** la revisión a las 3 horas dependía de que alguien tuviera abierta la pantalla de Gestión.
- **Decisión:** un Timer del gateway cada 5 minutos. El cierre corre a horas fijas, 10 minutos después de cada cambio de turno.
- **Consecuencias:** funcionan sin pantallas abiertas. El Timer se crea a mano en producción. Lo que hacen queda con rol `SYSTEM` y no cuenta como firma.

### DEC-005 — El gateway local relee el disco cada 10 segundos

- **Fecha:** 2026-10-22 · **Estado:** ✅ Aceptada · **Costo:** 🟢
- **Contexto:** `system.project.requestScan()` no existe en 8.1.19 y el escaneo normal es cada 5 minutos.
- **Decisión:** `-Dignition.projects.scanFrequency=10` en `ignition.conf`.

### DEC-004 — Siete objetos estándar; la respuesta se queda en el formulario

- **Fecha:** 2026-10-24 · **Estado:** ✅ Aceptada · **Costo:** 🔴
- **Contexto:** cada formulario tenía sus propios campos, colores y scripts.
- **Decisión:** los campos son vistas de `Objects/` con clases `PAPO/*`. El objeto entrega `answer`, y el `custom.item` sigue en el formulario.
- **Consecuencias:** un cambio de diseño se hace en un lugar. El guardado no cambió, así que el historial y los PDF siguen iguales.

### DEC-003 — La lógica va en `papo_core`

- **Fecha:** 2026-07 · **Estado:** ✅ Aceptada · **Costo:** 🔴
- **Contexto:** más de 200 vistas tenían copias del mismo script.
- **Decisión:** la vista llama una línea; la lógica vive en la Project Library.
- **Consecuencias:** un arreglo llega a todos los formularios. La Library se despliega siempre antes que las vistas.

### DEC-002 — Un registro es un solo JSON

- **Fecha:** 2025 · **Estado:** ✅ Aceptada · **Costo:** 🔴
- **Decisión:** todas las respuestas de un guardado van en `DataAnswer`, en una fila.
- **Consecuencias:** guardar es atómico y agregar preguntas no cambia tablas. A cambio, no se puede consultar una respuesta con SQL simple y todo pasa por `papo_core.report`.

### DEC-001 — Una vista por formulario y tipo de registro

- **Fecha:** 2025 · **Estado:** ✅ Aceptada · **Costo:** 🔴
- **Decisión:** cada `Form_<referencia>_<tipo>` es una vista de Perspective.
- **Consecuencias:** cada formulario se ajusta con libertad a su formato, pero hay 231 vistas y crear una exige el Designer. El módulo propuesto en [US-06](user_stories/US-06_administracion.md) cambiaría esto para los nuevos.

## Plantilla

```
### DEC-NNN — {la decisión en una línea}

- **Fecha:** · **Estado:** Propuesta | ✅ Aceptada | Reemplazada por DEC-NNN · **Costo:** 🟢🟡🔴
- **Contexto:** · **Opciones:** · **Decisión:** · **Consecuencias:**
```
