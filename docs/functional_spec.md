# Functional Spec — PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Cómo se comporta la aplicación hoy. Los requisitos y su fuente están en [papo_requirements.md](papo_requirements.md); las pantallas, en [wireframes/](wireframes/README.md). Si el código y este documento no coinciden, es un bug de uno de los dos: se registra en [bug_log.md](bug_log.md).

## 1. Actores

| Actor | Rol en Ignition | Pantallas en su menú |
|---|---|---|
| Operario | `Operator` | Formularios Puesta Punto |
| Supervisor | `Supervisor_PAPO` | Todas |
| Administrador | `Administrator` | Todas |
| Integrador | `INTEGRADOR` | Todas |
| Sistema | `SYSTEM` (no es un usuario) | — Cierre y revisión automáticos |

## 2. Conceptos

- **Ciclo:** los registros de un PAPO en una estación entre dos firmas de operario. Lo identifica el `RegisterCode`, que aumenta en 1 con cada cierre. La llave completa es estación-nodo + PAPO + `RegisterCode`.
- **Tipo de registro:** Inicio, 1 hora, cambio de referencia, Fin y otros. Define qué preguntas se muestran.
- **Turno:** 1 de 22:00 a 06:00, 2 de 06:00 a 14:00, 3 de 14:00 a 22:00, hora de Bogotá.
- **Día de producción:** empieza a las 22:00 del día anterior.

## 3. Flujo principal

```
 Operario entra ─► ve los formularios de su estación
        │
        ▼
 Abre un formulario ─► elige el tipo de registro ─► responde ─► Guardar ─► confirma
        ▲                                                          │
        └────────────── otro registro del turno ◄── "En proceso" ◄─┘
                                   │
          ┌────────────────────────┼─────────────────────────┐
          ▼                        ▼                         ▼
 Supervisor firma        3 h sin firma del         Operario firma
   → "Revisado"           supervisor → el             → "Finalizado"
                          sistema "Revisado"          y ciclo nuevo "Sin Iniciar"
                                                             ▲
                       Cambio de turno sin firma ─► el sistema cierra (06:10, 14:10, 22:10)
```

## 4. Estados

| Estado | Lo produce | Qué permite |
|---|---|---|
| **Sin Iniciar** | El cierre del ciclo anterior | Guardar el primer registro |
| **En proceso** | Cada registro guardado | Guardar más registros y las dos firmas |
| **Revisado** | La firma del supervisor o la revisión automática | Seguir guardando y la firma del operario. El supervisor no puede volver a firmar |
| **Finalizado** | La firma del operario o el cierre automático | Nada: el ciclo terminó |

Guardar un registro después de "Revisado" devuelve el ciclo a "En proceso". La firma del supervisor ya hecha se conserva.

## 5. Funciones

### FR-001 Ver los formularios de la estación · [US-01](user_stories/US-01_captura.md)

| Código | Comportamiento |
|---|---|
| FR-001.1 | Sin permisos de supervisor, la lista sale de la IP del equipo y los filtros no se muestran |
| FR-001.2 | Si la IP no está registrada, la pantalla queda vacía y el pie dice "Workstation no registrada" con la IP. Hoy el mismo texto sale también en estaciones válidas (BUG-004) |
| FR-001.3 | Con permisos, se ven todos los formularios y los filtros Sitio, Área, Estación y Ref. Los filtros se combinan |
| FR-001.4 | Hay una tarjeta por cada asignación de estación y nodo: un PAPO puede aparecer varias veces |
| FR-001.5 | El pie muestra el total y la cuenta por estado |

### FR-002 Llenar y guardar un registro · [US-01](user_stories/US-01_captura.md)

| Código | Comportamiento |
|---|---|
| FR-002.1 | Se muestra un botón por cada tipo de registro que tenga preguntas en la base |
| FR-002.2 | Sin formulario abierto se ve la tabla de respuestas del ciclo; al abrir uno, ocupa su lugar |
| FR-002.3 | El formulario se divide en secciones que se abren y cierran. Cerrar una sección no borra lo escrito |
| FR-002.4 | Los valores que vienen del PLC se muestran y se guardan con el registro |
| FR-002.5 | Las casillas se guardan como "Cumple" o "No Cumple". Sin marcar es "No Cumple" |
| FR-002.6 | Guardar pide confirmación. Al aceptar se crea un solo registro "En proceso" con todas las respuestas |
| FR-002.7 | Cancelar cierra el formulario sin guardar |
| FR-002.8 | Observaciones guarda además el turno y la hora |

### FR-003 Firma del operario · [US-02](user_stories/US-02_firmas.md)

| Código | Comportamiento |
|---|---|
| FR-003.1 | "Firma Operario" pide confirmación, marca el ciclo "Finalizado" y crea el siguiente "Sin Iniciar" |
| FR-003.2 | En `SO02-4502`, `SO02-1006`, `FO10-0601` y `AC10-0201` el botón dice "Finalizar" |

### FR-004 Firma del supervisor · [US-02](user_stories/US-02_firmas.md)

| Código | Comportamiento |
|---|---|
| FR-004.1 | Si quien tiene la sesión es supervisor, administrador o integrador, confirma y firma directo |
| FR-004.2 | Si la sesión es de un operario, se abre "Autenticación de supervisor" y firma quien se autentica. La sesión del operario no se cierra |
| FR-004.3 | A `Supervisor_PAPO` se le exige estar en un equipo con la IP de la estación. `Administrator` e `INTEGRADOR` no tienen esa validación |
| FR-004.4 | Un ciclo "Revisado" o "Finalizado" responde "El formulario ya esta firmado" |
| FR-004.5 | Desde Gestión se firma la fila elegida. Ahí solo firman `Supervisor_PAPO` y `Administrator`, y a los dos se les valida la IP de la estación. `INTEGRADOR` no puede (O-03) |

### FR-005 Cierre automático · [US-03](user_stories/US-03_automaticos.md)

| Código | Comportamiento |
|---|---|
| FR-005.1 | Corre a las 06:10, 14:10 y 22:10 |
| FR-005.2 | Cierra los ciclos "En proceso" o "Revisado" que empezaron antes del turno actual |
| FR-005.3 | Hace lo mismo que la firma del operario, a nombre de quien guardó el último registro, con rol `SYSTEM` y el comentario "Cierre automatico" con turno y hora |
| FR-005.4 | No toca Granja de ácidos ni Metalurgia, con todas sus líneas y celdas |

### FR-006 Revisión automática · [US-03](user_stories/US-03_automaticos.md)

| Código | Comportamiento |
|---|---|
| FR-006.1 | Corre cada 5 minutos |
| FR-006.2 | Marca "Revisado" el ciclo "En proceso" cuyo último Inicio tiene más de 3 horas y no tiene revisión posterior a ese Inicio |
| FR-006.3 | Queda a nombre del supervisor elegido en el Inicio; si no se eligió, "Sin supervisor". Siempre con rol `SYSTEM` |
| FR-006.4 | Un Inicio nuevo en el mismo ciclo vuelve a contar las 3 horas |

### FR-007 Gestión de formularios · [US-04](user_stories/US-04_gestion.md)

| Código | Comportamiento |
|---|---|
| FR-007.1 | Filtros Área, Línea, Formulario y Periodo. Inicio y Fin solo se editan en "Personalizado" |
| FR-007.2 | Filtrar por un área o una línea incluye sus celdas |
| FR-007.3 | Una fila por ciclo, con su último estado. Las filas "Finalizado" salen en verde |
| FR-007.4 | Al elegir una fila se genera su PDF. Sin fila elegida dice "Seleccione un registro en la tabla" |

### FR-008 Seguimiento General · [US-04](user_stories/US-04_gestion.md)

| Código | Comportamiento |
|---|---|
| FR-008.1 | Tres tablas: Formularios Realizados, Sin Firma Operario y Sin Firma Supervisor, con sus contadores |
| FR-008.2 | "Sin firma" significa que ninguna persona firmó: el cierre y la revisión automáticos no cuentan |
| FR-008.3 | Los filtros Área y Supervisor aplican a las tres tablas y a los contadores |
| FR-008.4 | Un ciclo entra al periodo si tuvo registros dentro de él, sin contar las firmas |

### FR-009 Tendencias · [US-05](user_stories/US-05_analisis.md)

| Código | Comportamiento |
|---|---|
| FR-009.1 | Al elegir un área se listan sus líneas, y en cada una sus formularios con sus variables |
| FR-009.2 | Marcar una variable la agrega a la gráfica |
| FR-009.3 | "Descargar Excel" exporta las variables de la gráfica en el rango visible, sin agrupar. Sin variables, avisa |

### FR-010 Análisis Estadístico · [US-05](user_stories/US-05_analisis.md)

| Código | Comportamiento |
|---|---|
| FR-010.1 | Filtros en cascada: Empresa, Sitio, Área, Línea y Formato |
| FR-010.2 | Muestra las referencias del formato, la gráfica con sus límites y los medidores de Cpk y Ppk |
| FR-010.3 | Cpk y Ppk vienen calculados en los tags de la línea. PAPO solo los muestra |

### FR-011 PDF del formato

| Código | Comportamiento |
|---|---|
| FR-011.1 | Cada referencia tiene su plantilla. Los clones usan la de su base |
| FR-011.2 | Recibe nodo, PAPO, ciclo y estación, y solo incluye los registros de esa estación |
| FR-011.3 | Imprime el nombre de quien firmó. Una firma automática no aparece como firma de una persona |

### FR-012 Administración de formularios · [US-06](user_stories/US-06_administracion.md)

💡 Propuesto, sin aprobar. No existe en la aplicación.

## 6. Matriz de permisos

| Acción | Operario | Supervisor | Administrador / Integrador |
|---|:-:|:-:|:-:|
| Ver los formularios de su estación | ✅ | ✅ | ✅ |
| Ver todos los formularios | — | ✅ | ✅ |
| Guardar registros | ✅ | ✅ | ✅ |
| Firmar como operario | ✅ | ✅ | ✅ |
| Firmar como supervisor en el formulario | — | ✅ en la estación | ✅ |
| Firmar como supervisor en Gestión | — | ✅ en la estación | ⚠️ Administrador, en la estación. Integrador, no (O-03) |
| Gestión y Seguimiento General | ⚠️ no en su menú, pero abren por dirección (BUG-001) | ✅ | ✅ |
| Tendencias y Análisis Estadístico | ⚠️ no en su menú, pero abren por dirección | ✅ | ✅ |

## 7. Fuera de alcance

- Editar o borrar un registro guardado.
- Editar plantillas de PDF desde la aplicación.
- Calcular Cpk y Ppk.
- Crear usuarios de Clarios.

## 8. Preguntas abiertas

Están en [papo_requirements.md](papo_requirements.md#preguntas-abiertas).

## Historial

| Fecha | Cambio |
|---|---|
| 2026-12-23 | Primera versión, escrita desde el código y la aplicación (DOC-001) |
