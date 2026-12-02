# papo_core — referencia de uso

Generado leyendo `cla-project/ignition/script-python/papo_core/*/code.py` y las vistas (2026-10-22).
Vistas que llaman a cada módulo: `.claude/ignition-graph/impact.json` (`used_by`). Función, componente y ubicación: escaneo del texto de cada `view.json` buscando `papo_core.<modulo>.<funcion>`.

Ruta del package: `cla-project/ignition/script-python/papo_core/`. Se llama sin prefijo `project.`.

## papo_core.items

impact.json: 2 vista(s) lo usan.

### `items.getRangeColor(value, minValue, maxValue, colorType="border")`

Devuelve el color hex (borde o texto) según si el valor está dentro del rango [minValue, maxValue]; neutro si está en rango o vacío.

**Llamado desde:** 2 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `NumericEntryField` | `propConfig:props.style.borderColor` | 17 |
| `NumericEntryField` | `propConfig:props.style.color` | 17 |
| `NumericEntryField_3` | `propConfig:props.style.borderColor` | 2 |
| `NumericEntryField_3` | `propConfig:props.style.color` | 2 |
| `NumericEntryField_1` | `propConfig:props.style.borderColor` | 2 |
| `NumericEntryField_1` | `propConfig:props.style.color` | 2 |
| `NumericEntryField_2` | `propConfig:props.style.borderColor` | 1 |
| `NumericEntryField_2` | `propConfig:props.style.color` | 1 |
| `NumericEntryField_4` | `propConfig:props.style.borderColor` | 1 |
| `NumericEntryField_4` | `propConfig:props.style.color` | 1 |
| `NumericEntryField_5` | `propConfig:props.style.borderColor` | 1 |
| `NumericEntryField_5` | `propConfig:props.style.color` | 1 |

- `Page/Embedded/Ensamble/Form_EA11-2501_2h`
- `Page/Embedded/Ensamble/Form_EA11-2601_1h`

## papo_core.overview

impact.json: 1 vista(s) lo usan.

### `overview.getPapoListFiltered(value)`

Filtra la lista cacheada de PAPOs por jerarquía completa (empresa/sitio/área/línea/estación/referencia) y rol.

**Llamado desde:** 1 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| nivel view (raíz del view.json) | `propConfig:custom.formats` | 1 |

- `Page/Overview_Papos`

### `overview.getCardPath(value)`

Construye el texto de origen de la tarjeta "De: topic/workstation" consultando la BD.

**Llamado desde:** ninguna vista.

> No tiene llamadas en vistas ni en otros scripts del proyecto.

## papo_core.register

impact.json: 235 vista(s) lo usan.

### `register.recopile(flexContainer, root)`

Recorre recursivamente un FlexContainer y recolecta los custom.item {papoItemID, registerTypeID, answer}.

**Llamado desde:** 235 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `root` (componente) | `customMethod:answerRecopile` | 235 |

Vistas: 235 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `register.save(root)`

Recolecta las respuestas de `FlexContainerGroup1` a `FlexContainerGroupN` (N = cantidad de grupos; en CU11-0101_start el 8 es una copia oculta del 1 y no se guarda) y guarda un único registro en registerhistory (formularios start y end). El último RegisterCode se lee con `ORDER BY RegisterCode DESC`.

**Llamado desde:** 235 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `root` (componente) | `messageHandler:saveDataRoot` | 235 |

Vistas: 235 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

## papo_core.report

impact.json: 0 vista(s) lo usan.

Todas las consultas leen solo el ciclo de la estación del reporte cuando el visor pasa `workstationNodeID` (Gestión); sin él leen el ciclo por nodo, como antes (v2.3.0). Cada registro de una sección trae `user`, `date`, `shift` (turno de la planta con `papo_core.ui.getShift`: T1 22–06, T2 06–14, T3 14–22) y `hora_registro` (HH:mm:ss) (v2.3.1).

### `report.build(data, sections, history="RegisterHistoryStation", signatures="role", signaturePrefix=('firmaAdministrator', 'firmaOperator'))`

La única llamada del script de un reporte: la lista de secciones dice qué tipos de registro lee y con qué clave los usa la plantilla; el motor llena cada sección, el comentario, las firmas y la lista del historial. Lo que solo tiene un formulario se escribe en unas líneas después de la llamada.

- Sección: `types`, `name`, `slot` (`"record"`: una clave por registro, `name1`…`nameN`; `"single"`: todos en `name`), `normalize` (check/yn/ok/raw), `reprocessedIds`, `reprocessedMode` (check/quality), `reprocessedName` (numerado como la sección; las marcas salen ✔ en cumple y ✘ en no cumple), `reprocessedNormalize` (cómo se escriben las marcas; por defecto el de la sección, p. ej. `"ok"` → OK / N OK)
- `reprocessed`: más grupos de marcas por sección (`ids`, `name`, `mode` check / quality / yn → `siItemID`/`noItemID` / ok → la clave del ítem con OK / NO OK / number → `number{valor}papoItemID`, `normalize`); `typeName`: además `name{N}_type` con el nombre del tipo de registro
- `signatures="role"`: como los scripts de reportes (Supervisor_PAPO → `firmaAdministrator1`, `2`…; Operator → `firmaOperator`). `"roleLast"`: una sola `firmaAdministrator` y una `firmaOperator`, la última de cada una (`signatureRoles` dice qué roles firman como supervisor). `"status"`: Revisado / Finalizado, como `extractReportData`
- `headerFromFirst` (sección): si el ciclo no tiene registros de la sección, su primera casilla igual recibe `user`, `date`, `shift` y `hora_registro` del primer formulario del ciclo (encabezado de un reporte cuyo Inicio no se llenó); las preguntas quedan vacías. Lo usa EA11-1603
- `history`: clave de la lista del historial filtrada por estación; la tabla de la plantilla usa `list-key`, `grouping key` y los títulos de fila con esa clave (la consulta `RegisterHistory` del reporte no tiene estación)
- Cierre automático (firma de `autoCloseOpenForms`, `role: "SYSTEM"`): `data["autoClose"]` trae el aviso de la última página ("Cierre automático el dd/MM/yyyy a las HH:mm, sin firma del operario. Inició: <usuario del primer formulario>"; texto vacío en los demás ciclos), el historial dice "Cierre automático" en Estado y ningún modo de firmas la toma como firma del operario. Todas las plantillas tienen `@autoClose@` en la última página (sobre la tabla del historial; en Pacífico, al final de la página)
- Revisión automática (firma de `autoReviewOpenForms`, `role: "SYSTEM"` con Status "Revisado"; desde v2.11.0 el cierre automático es solo `role: "SYSTEM"` con Status "Finalizado"): el historial dice "Revisión automática" en Estado y en Global ID el supervisor encargado (ver `sign.autoReviewOpenForms`); ningún modo de firmas la toma como firma del supervisor (la casilla queda en blanco) y no genera el aviso `autoClose`

**Llamado desde:** los 65 reportes con script desde el 2026-10-28 (todos salvo `Default` y la copia de `Deleted/`; detalle en `.claude/docs/qa/reportes-build-informe.md`). Antes: reportes `Clarios/Andina/F&A/AC10-0202`, `AC10-0301`, `AC10-1101`, `CA02-2102` (piloto del 2026-10-27), `AC10-0801`, `TE11-2601`, `FO10-0100`, `FO10-0601` y `FO10-1701` (segunda familia), `OREC/EJ11-0102`, `EC11-0101`, `RJ11-0101`, `EJ11-0101`, `EJ07-0101`, `PO07-0101` y `Metalurgia/SO02-1006` (familia OREC; comparado en sombra con `.claude/skills/papo-qa/scripts/report_shadow.py`); su tabla "Historial de registros" (última página) lee `RegisterHistoryStation`, así que también se filtra por estación.

### `report.extractReportData(data, sections, signaturePrefix=('firmaAdministrator', 'firmaOperator'))`

Extrae y aplana datos de registerhistory al dict del reporte según una lista de secciones configuradas (tipos, nombre, max, normalize).

**Llamado desde:** reporte `Clarios/Andina/Metalurgia/FU10-0202` (desde 2026-10-22; secciones `inicio` tipo 7 y `hallazgo` tipo 15 con max 10, normalize raw).

> El grafo no analiza los reportes (son binarios): las llamadas desde reportes se registran aquí a mano.

### `report.extractReportDataAuto(data)`

Variante autoconfigurada: descubre los RegisterTypeID en papoitem_registertype y arma las secciones desde registertype.Description.

**Llamado desde:** ninguna vista.

> Igual que extractReportData: sin llamadas en archivos de texto; los reportes no se analizan.

### `report.extractShiftChecklist(data, typeIDs, prefix="t", marks=None)`

Checklists que se llenan una vez por turno con columnas OK / X / N/A: agrupa los registros del ciclo por el turno de su Timestamp (`papo_core.ui.getShift`), toma el último de cada turno y deja `data["t1"]`, `data["t2"]`, `data["t3"]` con `ok{ID}` (✔ si Cumple), `x{ID}` (✘ si No Cumple), `na{ID}` (✔ si N/A), `user` (quien llenó ese turno) y `date`. En la plantilla: `@t2.ok11260@`, `@t2.x11260@`, `@t2.na11260@`, `@t2.user@`.

**Llamado desde:** reporte `Clarios/Andina/Metalurgia/FU10-0202` (tipo 11 Diario).

## papo_core.sign

impact.json: 96 vista(s) lo usan.

### `sign.supervisorOpt(root)`

Devuelve la lista ordenada de nombres completos de usuarios con rol Supervisor_PAPO para poblar el dropdown.

**Llamado desde:** 94 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| nivel view (raíz del view.json) | `events.system.onStartup` | 94 |

Vistas: 94 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `sign.signOperator(root)`

Firma de operario: inserta type 10 "Finalizado" + Idle type 12 "Sin Iniciar" con RegisterCode + 1.

**Llamado desde:** ninguna vista.

> Sin llamadas: Digitalizacion_Template sigue con la lógica de firma inline en su handler signOperator.

### `sign.requestSupervisorAuth(button)`

Entrada del botón Firma Supervisor: valida estado e IP y pide confirmación (mensaje signSuper) o abre el popup Page/PopUps/Authenticator.

**Llamado desde:** ninguna vista.

> Sin llamadas en vistas todavía (firmas en migración en Digitalizacion_Template).

### `sign.signSupervisor(root)`

Firma de supervisor directa con el usuario logueado (type 10 "Revisado").

**Llamado desde:** ninguna vista.

> Sin llamadas en vistas ni dentro del módulo (el handler signSuper no la invoca aún).

### `sign.signSupervisorFromSelection(root)`

Firma de supervisor sobre la fila seleccionada en una tabla de gestión (root.view.custom.selection).

**Llamado desde:** 2 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `root` (componente) | `messageHandler:signPapoSup` | 2 |

- `Page/Gestion`
- `Page/Gestion Gerencia`

### `sign.authenticateAndSign(popup)`

Autentica al supervisor desde el popup (credenciales, rol e IP) y ejecuta la firma.

**Llamado desde:** ninguna vista.

> Sin llamadas: Page/PopUps/Authenticator no referencia papo_core.

### `sign.autoCloseOpenForms(dbConnection)`

Cierra automáticamente los ciclos que siguen abiertos ("En proceso" o "Revisado") 10 minutos después del cambio de turno, si empezaron antes del turno en curso (Finalizado + Sin Iniciar, a nombre del operario del último formulario; comentario con el turno del ciclo). Excluye Granja de ácidos y Metalurgia por el nodo del formulario, con sus líneas y celdas.

**Llamado desde:** ninguna vista.

> Llamada desde el **Scheduled Script de gateway** del proyecto (`ignition/event-scripts/data.bin`, binario; el grafo no lo analiza), cron `10 6,14,22 * * *` (06:10, 14:10, 22:10): `papo_core.sign.autoCloseOpenForms("papo_db")`. Observación: la conexión está hardcodeada en ese script.

### `sign.autoReviewOpenForms(dbConnection, minutes=180, userSources=("ClariosAD", "papo_db_users"))`

Revisión automática: marca "Revisado" los ciclos "En proceso" sin firma del supervisor `minutes` después de su último Inicio (tipo 7), una sola vez por ciclo. Firma tipo 10 con la hora del gateway y, como el cierre automático lleva al operario, lleva al supervisor encargado: `[User]` = Global ID del supervisor elegido en el campo "Supervisor" del Inicio del ciclo (el último Inicio que lo tenga), buscado por nombre completo entre los usuarios Supervisor_PAPO de `userSources` como arma el desplegable `supervisorOpt` (si ningún usuario coincide queda el nombre tal cual; si el Inicio no tiene supervisor, "Sin supervisor"). DataAnswer `{"user": <Global ID>, "role": "SYSTEM", "name": "Revision", "lastname": "Automatica", "supervisor": <nombre del Inicio>, "comment": "T: <turno>, Inicio: HH:MM - Revision automatica: sin firma del supervisor 3 h despues del Inicio"}`. No es firma de ese supervisor: reportes, Gestión Gerencia y la firma del supervisor dejan fuera `role: "SYSTEM"`. Los user sources se leen solo cuando un ciclo vencido tiene supervisor; uno que no se puede leer se salta con un warn (en local no hay ClariosAD). Lee solo las filas de las últimas 48 h (límite por ID, ~6 ms) y el INSERT lleva `NOT EXISTS`, así que dos corridas seguidas no duplican. Aplica a todas las áreas (como la firma NA de Gestión que reemplaza). Devuelve cuántos ciclos marcó.

**Llamado desde:** ninguna vista.

> Llamada desde el **Timer Script de gateway** del proyecto (Gateway Events → Timer, cada 300000 ms, fixed delay): `papo_core.sign.autoReviewOpenForms("papo_db")`. Reemplaza el binding `custom.signature` de `Page/Gestion` (firma NA, quitado el 2026-12-02), que solo corría con una sesión de Gestión abierta, firmaba tarde y duplicaba con dos sesiones. Gestión Gerencia y los reportes no la cuentan como firma del supervisor.

## papo_core.ui

impact.json: 238 vista(s) lo usan.

### `ui.toggleSection(root, sectionIndex)`

Acordeón: expande el FlexContainerGroup de la sección clicada y colapsa los demás.

**Llamado desde:** 235 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `root` (componente) | `customMethod:toggleFlexRoot` | 235 |

Vistas: 235 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `ui.initForm(root)`

Inicializa el formulario al arrancar: `initialPapoDateTime` = ahora y rehace `custom.insights` con esa hora (el binding ya había corrido con la hora del diseño; `ui` v1.3.0).

**Llamado desde:** 235 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| nivel view (raíz del view.json) | `events.system.onStartup` | 235 |

Vistas: 235 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `ui.preInsight(root, value)`

Antepone turno y hora de `initialPapoDateTime` al comentario: " | T: {shift}, H: {HH:MM} - {value}" (turno con `getShift`, hora America/Bogota; `ui` v1.2.1).

**Llamado desde:** 235 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| nivel view (raíz del view.json) | `propConfig:custom.insights` | 235 |

Vistas: 235 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `ui.prefillLast(root, itemIDs, comment=False)`

Precarga campos `Objects/*` con las respuestas del último registro del mismo `registerTypeID` guardado en el ciclo abierto de la estación (misma WorkstationNodeID y PapoID, último RegisterCode, el que usa `register.save`). El primer registro de ese tipo en el ciclo abre vacío. Escribe `params.value` (lo que se ve) y `params.answer` (lo que recolecta `register.save`, aunque la sección no se abra y el objeto no se monte); el checkbox se marca si la respuesta es su `trueValue`. Con `comment=True` también pone en Observaciones el comentario de ese registro sin el prefijo de turno y hora, y rehace `custom.insights`. Va en el `onStartup` después de `initForm`. No listar campos que leen tags del PLC (`ui` v1.5.0).

**Llamado desde:** ninguna vista. `Form_TE11-0601_30min` la usó hasta el 2026-12-02, cuando se quitó la precarga a pedido del usuario; la función queda disponible en `ui` v1.5.0.

### `ui.carryOver(root, itemMap, registerTypeIDs=None)`

Precarga campos `Objects/*` con la respuesta de **otra** pregunta de los últimos registros del mismo `registerTypeID` (o de los tipos de `registerTypeIDs`, leídos juntos) guardados en la estación (misma WorkstationNodeID y PapoID, en cualquier ciclo: el registro de un turno nuevo arranca con el del turno anterior). Para cada pregunta de origen toma el registro más reciente en que se llenó; los registros guardados con esa pregunta vacía se saltan (revisa hasta `CARRY_SCAN` = 50 registros). `itemMap` es `{papoItemID destino: papoItemID origen}`. Escribe `params.value` y `params.answer` como `prefillLast`; el campo sigue editable. Si la pregunta de origen nunca se llenó, el campo queda como está. Va en el `onStartup` después de `initForm` (`ui` v1.6.0).

**Llamado desde:** 1 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| nivel view (raíz del view.json) | `events.system.onStartup` | 1 |

- `Page/Embedded/F&A/Form_GR10-0501_end` (`{6022: 6025, 6026: 6029, 6053: 6054, 6057: 6058, 6061: 6062, 6065: 6066, 6069: 6070}, [8, 7]`: Inv. Inicial de Tanque de soda 32% y de H2SO4 con el Inv. Final, y la I de los 5 equipos de Toma de datos con la F, del último Fin que la tiene llena; lee también los Inicio (7) para los registros guardados antes de que Equipos y Toma de datos pasaran al Fin)

### `ui.confirmSave()`

Muestra el diálogo estándar de confirmación de guardado; al confirmar envía el mensaje saveDataRoot.

**Llamado desde:** 237 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `Button_Apply_0` | `events.dom.onClick` | 133 |
| `Button_Apply` | `events.dom.onClick` | 104 |

Vistas: 237 Form_* (detalle por vista en `MIGRATION_STATUS.md`).

### `ui.signalIndicatorHtml()`

Devuelve el HTML del indicador de señal con el servidor del encabezado. El script corre en el navegador (los bindings corren en el gateway y no ven la red de la tablet): cada 5 s pide `/StatusPing` y pinta barras con el promedio de las últimas 3 respuestas: Buena (≤ 300 ms), Regular (≤ 800 ms), Débil (más) o Sin conexión (sin respuesta en 3 s o equipo sin red). Viaja en base64 y lo ejecuta una imagen oculta que falla al cargar, dentro de un Markdown con `escapeHtml: false` (truco, no función oficial de Perspective; volver a probar si se actualiza Ignition). Solo muestra (`ui` v1.4.0).

**Llamado desde:** 1 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `Signal` | `propConfig:props.source` (`runScript(..., 0)`) | 1 |

- `Header/Header`

### `ui.getSecurityImage(papoItemID,dbConnection)`

Devuelve la ruta /system/images/EPP/... de la imagen de EPP según la descripción del papoItem.

**Llamado desde:** 2 vista(s).

| Componente | Ubicación | Veces |
|---|---|---|
| `Image` | `propConfig:props.source` | 5 |
| `Image_0` | `propConfig:props.source` | 1 |

- `Page/Embedded/F&A/Form_AC10-0201_start`
- `Page/Embedded/F&A/Form_FO10-1701_start`

> Observación: no tiene try/except y si el papoItem no existe `url` queda sin definir (NameError).

