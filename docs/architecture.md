# Arquitectura — PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Qué piezas hay, dónde vive cada responsabilidad y por qué. Para el detalle de cada función: [USAGE.md](../.claude/docs/USAGE.md). Para las tablas: [db_schema.md](db_schema.md).

## Vista general

```mermaid
flowchart LR
  subgraph Piso
    PC[PC de estación<br/>1920x1080]
    TB[Tablet<br/>1280x800]
  end
  subgraph Gateway[Gateway Ignition 8.1.19]
    PV[Vistas Perspective]
    PL[Project Library<br/>papo_core, sql, db]
    EV[Eventos de gateway<br/>cierre y revisión]
    RP[Reportes PDF]
    TG[(Tags UNS<br/>e historiador)]
  end
  DB[(SQL Server<br/>papo_db)]
  AD[Directorio<br/>ClariosAD]
  PLC[PLC de planta]

  PC --> PV
  TB --> PV
  PV --> PL --> DB
  EV --> PL
  PV --> RP --> PL
  PLC --> TG --> PV
  PV -.login.-> AD
```

## Capas

| Capa | Responsabilidad | Dónde |
|---|---|---|
| **Vista** | Distribución y bindings. Los scripts son llamadas de una línea | `com.inductiveautomation.perspective/views/` |
| **Objetos** | Los siete campos estándar: casilla, texto, número, lista, etiqueta, opciones y fecha | `views/Objects/` |
| **Estilo** | Clases `PAPO/*`. La vista no escribe colores ni bordes | `style-classes/PAPO/`, `gateway-themes/` |
| **Lógica** | Guardar, firmar, cerrar, revisar, armar reportes | `ignition/script-python/papo_core/` |
| **Procesos** | Cierre y revisión automáticos | Eventos del gateway |
| **Reportes** | Una plantilla por referencia; todas llaman `papo_core.report.build` | `com.inductiveautomation.reporting/reports/` |
| **Datos** | Tablas de PAPO | SQL Server, conexión `papo_db` |

## Project Library

| Módulo | Qué hace |
|---|---|
| `papo_core.register` | Recoge las respuestas del formulario y las guarda |
| `papo_core.ui` | Secciones, precarga, confirmación de guardado, turno, señal |
| `papo_core.sign` | Firmas, cierre automático, revisión automática |
| `papo_core.report` | Arma los datos de cada PDF |
| `papo_core.overview` | Lista y filtros de las tarjetas |
| `papo_core.items` | Color por rango, texto de las preguntas, sumas del ciclo |
| `sql` | Consultas de los filtros y del historial de Gestión |
| `db` | Respaldo y restauración de tablas |
| `treeScriptingPAPO` | Menú lateral |
| `users` | Usuarios de respaldo y supervisores por área |

`mes_core`, `treeScriptingMES`, `alerts`, `logging`, `utils` y `testClaudeSync` están en el proyecto pero no son de PAPO o no participan en su flujo.

## Cómo se guarda un registro

```mermaid
sequenceDiagram
  actor O as Operario
  participant F as Form_*
  participant R as papo_core.register
  participant D as registerhistory
  O->>F: Guardar
  F->>O: ¿Seguro?
  O->>F: Si
  F->>F: mensaje saveDataRoot
  F->>R: save(self)
  R->>R: recorre FlexContainerGroupN y junta cada custom.item
  R->>D: un INSERT, "En proceso", último RegisterCode
  R->>F: refreshTable y closeEmbeded
```

Cada campo declara su respuesta en `custom.item` = `{papoItemID, answer, registerTypeID}`. Si un campo no tiene `custom.item`, o está fuera de un `FlexContainerGroupN`, **no se guarda y no hay error**. Es la causa más común de respuestas perdidas.

## Cómo se abre un formulario

El Template arma la ruta de la vista con el área del nodo, la referencia y el tipo:

```
Page/Embedded/<área>/Form_<referencia>_<tipo>
```

Por eso el nombre de la carpeta y de la vista son parte del contrato. Un nombre distinto da "View Not Found".

## Procesos automáticos

| Proceso | Cuándo | Función | Dónde está configurado |
|---|---|---|---|
| Cierre de turno | `10 6,14,22 * * *` | `papo_core.sign.autoCloseOpenForms("papo_db")` | Evento programado, en el repo (`event-scripts/data.bin`) |
| Revisión a las 3 h | Cada 5 minutos | `papo_core.sign.autoReviewOpenForms("papo_db")` | Timer creado a mano en producción. **No está en el repo** |

En el mismo archivo de eventos hay dos timers que no son de PAPO: `claude-code-sync` (sin función en 8.1.19) y un simulador de tags de `MZ07-0101`. Ver [backlog.md](backlog.md).

## Identidad

| Pregunta | Cómo se responde |
|---|---|
| ¿Quién es? | Login con `ClariosAD`; `papo_db_users` si no responde |
| ¿Qué puede hacer? | Roles de la sesión: `Operator`, `Supervisor_PAPO`, `Administrator`, `INTEGRADOR` |
| ¿En qué estación está? | IP del cliente contra `workstation.IpAddress` |
| ¿Fue una persona? | El rol `SYSTEM` en la firma dice que fue el gateway |

## Tags

- `[UNS]Clarios/UI/Views/Overview_Papos/Papos_Info`: la lista de tarjetas del Overview, en JSON. Se calcula en el gateway; su definición no está en el repo.
- `[UNS]<ruta del nodo>/UI/<formulario>/…`: variables del proceso. `CPK/` trae la capacidad ya calculada.

Los tags viven en el gateway. El repo solo tiene una exportación de referencia en `.tags/`.

## Decisiones que explican la forma actual

Están en [decision-log.md](decision-log.md). Las que más pesan:

- Una vista por formulario y tipo, no un motor genérico (DEC-001).
- Todo el registro en un solo JSON (DEC-002).
- Lógica en `papo_core`, vistas con llamadas de una línea (DEC-003).
- Los procesos automáticos corren en el gateway (DEC-006).

## Puntos frágiles

| Riesgo | Consecuencia | Qué lo contiene hoy |
|---|---|---|
| Sin llaves foráneas | Un ID errado no falla: guarda mal | papo-lint y papo-qa |
| `DataAnswer` es texto JSON | No se puede consultar una respuesta con SQL simple | `papo_core.report` |
| La estación depende de la IP | Si cambia la IP, el operario no ve formularios | Aviso en el pie del Overview |
| El Timer de revisión no está en el repo | Un gateway nuevo no lo tendría | Anotado en [devops_pipeline.md](devops_pipeline.md) |
| 231 vistas de formulario | Un cambio común toca muchas vistas | Objetos y clases compartidos |
