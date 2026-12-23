# Base de datos — PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Guía de lectura de `papo_db`. La definición completa, columna por columna, está en [DATABASE_SCHEMA.dbml](../.claude/docs/DATABASE_SCHEMA.dbml), generada desde la base; si algo no coincide, manda ese archivo.

**Motor:** SQL Server · **Conexión en Ignition:** `papo_db` · **No hay llaves foráneas:** todas las relaciones son lógicas.

## Mapa

```mermaid
erDiagram
  node ||--o{ node : "ParentNodeID"
  node ||--o{ nodepapo : ""
  papo ||--o{ nodepapo : ""
  papo ||--o{ papo : "MasterPapoID"
  papo ||--o{ papoitem : ""
  papoitem ||--o{ papoitem_registertype : ""
  registertype ||--o{ papoitem_registertype : ""
  node ||--o{ workstationnode : ""
  workstation ||--o{ workstationnode : ""
  workstationnode ||--o{ registerhistory : ""
  papo ||--o{ registerhistory : ""
  registertype ||--o{ registerhistory : ""
```

## Tablas

| Tabla | Qué guarda | Filas* |
|---|---|:-:|
| `node` | La planta: ENTERPRISE > SITE > AREA > LINE > CELL | 82 |
| `papo` | Catálogo de formularios. `MasterPapoID` apunta a la base cuando es un clon | 74 |
| `nodepapo` | Qué formularios tiene cada nodo | 87 |
| `papoitem` | Las preguntas, con su tipo de respuesta | 3.213 |
| `registertype` | Los tipos de registro | 22 |
| `papoitem_registertype` | En qué tipos de registro sale cada pregunta | 3.954 |
| `workstation` | Las estaciones y su IP | 48 |
| `workstationnode` | Qué estación atiende qué nodo | 70 |
| `registerhistory` | **Todo lo registrado**, incluidas las firmas | 17.522 |
| `users`, `roles`, `user_roles` | Usuarios de respaldo | — |

\* Base de pruebas, 2026-12-23. Las tablas `scada_*` son internas de Ignition y están vacías; `fa_cpk_*` son de otro proyecto.

## `registerhistory`

Es la tabla central: una fila por guardado, por firma y por ciclo nuevo.

| Columna | Significado |
|---|---|
| `Timestamp` | Hora del gateway |
| `DataAnswer` | JSON con las respuestas o con los datos de la firma |
| `Status` | "Sin Iniciar", "En proceso", "Revisado" o "Finalizado" |
| `RegisterTypeID` | Qué clase de fila es |
| `RegisterCode` | Número del ciclo dentro de la estación y el PAPO |
| `User` | Usuario que lo hizo |
| `PapoID`, `NodeID`, `WorkstationID`, `WorkstationNodeID` | Dónde |

**Un ciclo, fila por fila:**

| RegisterCode | Tipo | Status | Quién |
|:-:|---|---|---|
| 5 | 12 Idle | Sin Iniciar | Quien cerró el ciclo 4 |
| 5 | 7 Inicio de turno | En proceso | Operario |
| 5 | 1 Una hora | En proceso | Operario |
| 5 | 10 Firma | Revisado | Supervisor, o `SYSTEM` |
| 5 | 10 Firma | Finalizado | Operario, o `SYSTEM` |
| 6 | 12 Idle | Sin Iniciar | El mismo cierre |

**`DataAnswer` de un registro:**

```json
{"items": [
  {"papoItemID": 11101, "answer": "Cumple", "registerTypeID": 7},
  {"papoItemID": 11102, "answer": 12.5, "registerTypeID": 7},
  {"insights": "T: 2, H: 08:25 - sin novedad", "registerTypeID": 7, "user": "operario", "timestamp": "…"}
]}
```

En una firma, `DataAnswer` trae usuario, nombre, apellido y rol. Rol `SYSTEM` = proceso automático.

## Tipos de registro

| ID | Tipo | ID | Tipo |
|:-:|---|:-:|---|
| 1 | Una hora | 11 | Diario |
| 2 | Dos horas | **12** | **Idle: marca un ciclo nuevo** |
| 3 | Media hora | 13 | Cada 30 minutos |
| 4 | Cuatro horas | 14 | Rechazos |
| 5 | Cambio de referencia | 15 | Hallazgo |
| 6 | Mantenimiento | 16 | Ingreso de baterías |
| **7** | **Inicio de turno** | 17 | Salida de baterías |
| 8 | Fin de turno | 18 | Defectos |
| 9 | Mitad de turno | 19 · 20 | Paro · Barcada |
| **10** | **Firma** | 1000 · 1001 | Deprecated · Item |

## Reglas para consultar

1. **Último ciclo:** `ORDER BY RegisterCode DESC`. Nunca por `Timestamp`: la firma y el Idle comparten la hora exacta y el orden es al azar.
2. **Llave del ciclo:** `WorkstationNodeID` + `PapoID` + `RegisterCode`. Con `NodeID` se mezclan dos estaciones del mismo nodo.
3. **Preguntas de un clon:** `COALESCE(MasterPapoID, ID)`.
4. **Parámetros siempre con `?`**, nunca texto concatenado.
5. **La conexión sale de `custom.dbConnection`**, nunca escrita en el script de una vista.
6. **Cálculos de firma humana:** excluir las filas cuyo rol es `SYSTEM`.

## Reglas para cambiar

- Todo cambio va en un `.sql` en [`.claude/docs/sql/`](../.claude/docs/sql/), con fecha en el nombre, su forma de revertir y solo caracteres ASCII.
- Se puede correr dos veces sin dañar nada.
- Las preguntas van **sin tildes ni ñ** (DEC-008).
- No se cambia el `ID` de una pregunta: el historial y los PDF la buscan por él.
- Producción la modifica el líder. Un agente solo entrega el `.sql` y el `SELECT` que lo comprueba.
- Después del cambio se actualiza `DATABASE_SCHEMA.dbml` si cambió una tabla.
