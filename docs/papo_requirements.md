# Requisitos — PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

## Qué es y qué no es este documento

- **Es** la lista de lo que PAPO debe cumplir, con su fuente y su estado. El comportamiento detallado está en [functional_spec.md](functional_spec.md).
- **No es** un plan de trabajo: lo pendiente va en [backlog.md](backlog.md).
- PAPO ya está construido. Los requisitos se escribieron en 2026-12 a partir del alcance firmado, el manual, las notas de versión y la aplicación en uso.

**Estado de cada requisito**

| Marca | Significa |
|---|---|
| ✅ | Implementado y comprobado en el código o en la aplicación |
| 🟡 | Implementado en parte |
| ❓ | Sin confirmar: no se encontró en la aplicación o falta una decisión (ver Preguntas abiertas) |
| 💡 | Propuesto, sin aprobar |

**Fuentes:** [CH] Charter 2025-09-03 · [MU] Manual de usuario v8, 2025-10-17 · [RN] Notas de versión 1.1.0, 2026-03-13 · [SAT] Notas de aceptación en sitio, 2026-05-20 · [LP] decisión del líder del proyecto durante 2026.

## 1. Captura de registros

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| CAP-01 | El operario ve solo los formularios de su estación, reconocida por la IP del equipo | [MU] | ✅ |
| CAP-02 | Supervisores y administradores ven todos los formularios, con filtros de sitio, área, estación y referencia | [MU] | ✅ |
| CAP-03 | Cada tarjeta muestra referencia, nombre, estado, último registro, quién lo hizo y su ubicación | [MU] | ✅ |
| CAP-04 | Cada formulario ofrece un botón por tipo de registro que tenga preguntas | [MU] | ✅ |
| CAP-05 | Captura híbrida: valores escritos por el operario y valores leídos del PLC en el mismo formulario | [CH] | ✅ |
| CAP-06 | Los valores fuera de rango se distinguen por color | [SAT] | 🟡 Hay ítems sin rango definido |
| CAP-07 | Guardar pide confirmación y crea un solo registro con todas las respuestas | [MU] | ✅ |
| CAP-08 | Las respuestas guardadas del ciclo se ven en una tabla, una columna por registro | [MU] | ✅ |
| CAP-09 | El Inicio permite indicar el supervisor del turno; no es obligatorio | [RN] | ✅ |
| CAP-10 | Alarmas y recordatorios para el ingreso manual, por formulario | [CH] | ❓ O-01 |
| CAP-11 | Los cálculos pedidos en sitio se hacen en el formulario (peso de pasta, producción de refinación, plomo total) | [SAT] | ❓ O-02 |

**Aceptación:** un registro guardado muestra los mismos valores en la tabla del formulario, en `registerhistory` y en el PDF.

## 2. Firmas

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| FIR-01 | Doble firma digital: operario y supervisor | [CH] | ✅ |
| FIR-02 | La firma del operario cierra el ciclo y deja el formulario listo para el siguiente | [MU] | ✅ |
| FIR-03 | El supervisor puede firmar en la estación sin cerrar la sesión del operario | [RN] | ✅ |
| FIR-04 | El supervisor también puede firmar desde Gestión | [MU] | ✅ |
| FIR-05 | El supervisor solo firma desde un equipo de la estación del formulario | [MU] [RN] | ✅ |
| FIR-06 | Administradores e integradores firman desde cualquier equipo | [LP] | 🟡 En Gestión, al administrador se le valida la estación y el integrador no puede firmar (O-03) |
| FIR-07 | Un formulario ya firmado no se puede volver a firmar | [MU] | ✅ |
| FIR-08 | El supervisor tiene 3 horas desde el Inicio para firmar | [RN] | ✅ Lo aplica la revisión automática |

**Aceptación:** la firma guarda usuario, nombre, rol y hora del gateway, y el PDF muestra cada nombre en su casilla.

## 3. Cierre y revisión automáticos

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| AUT-01 | A las 06:10, 14:10 y 22:10 se cierran los ciclos que quedaron abiertos del turno anterior | [LP] | ✅ |
| AUT-02 | Los 10 minutos después del cambio de turno son para que el operario firme | [LP] | ✅ |
| AUT-03 | Un ciclo que empezó en el turno actual no se cierra | [LP] | ✅ |
| AUT-04 | Granja de ácidos y Metalurgia no tienen cierre automático: sus ciclos duran varios turnos | [LP] | ✅ |
| AUT-05 | A las 3 horas del Inicio sin firma del supervisor, el ciclo queda "Revisado" | [MU] [LP] | ✅ |
| AUT-06 | Los dos procesos corren en el gateway y no dependen de que haya una pantalla abierta | [LP] | ✅ |
| AUT-07 | Una acción automática se distingue de una firma humana en reportes y seguimiento | [LP] | ✅ |

**Aceptación:** correr el proceso dos veces seguidas no crea registros repetidos.

## 4. Gestión y seguimiento

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| GES-01 | Buscar formularios por área, línea, formulario y periodo | [MU] | ✅ |
| GES-02 | Periodos: turnos 1, 2 y 3, día anterior, día actual, semana, mes y personalizado | [MU] | ✅ |
| GES-03 | El día de producción empieza a las 22:00 del día anterior, con el turno 1 | [LP] | ✅ |
| GES-04 | Ver el PDF del formulario elegido sin salir de la pantalla | [MU] | ✅ |
| GES-05 | Ver qué formularios quedaron sin firma de operario y sin firma de supervisor, por área y supervisor | [LP] | ✅ |
| GES-06 | Gestión y Seguimiento General son solo para supervisores | [MU] | 🟡 El menú los oculta, pero abren por dirección (BUG-001) |

## 5. Reportes

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| REP-01 | Cada PAPO genera el PDF de su formato oficial | [CH] | ✅ |
| REP-02 | El PDF incluye solo los registros de la estación y el ciclo elegidos | [LP] | ✅ |
| REP-03 | Los clones usan la plantilla de su base | [LP] | ✅ |
| REP-04 | El PDF se genera automáticamente por turno o lote | [CH] | ❓ O-04: hoy se genera al consultarlo |

## 6. Análisis

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| ANA-01 | Tendencias de las variables de cada formulario, por área y línea | [MU] | ✅ |
| ANA-02 | Descargar a Excel las variables que están en la gráfica | [CH] [RN] | ✅ |
| ANA-03 | Cpk y Ppk de las variables, con sus límites | [MU] | ✅ |
| ANA-04 | El operario puede consultar Tendencias y Análisis Estadístico | [MU] | ❓ O-05: su menú solo muestra Formularios |

## 7. Acceso

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| ACC-01 | Cada persona entra con su Global ID | [CH] | ✅ |
| ACC-02 | Si el directorio de Clarios no responde, hay una fuente de usuarios de respaldo | [LP] | ✅ |
| ACC-03 | Varias personas pueden usar el mismo equipo con ventanas separadas de Workstation | [MU] | ✅ |
| ACC-04 | Las contraseñas de respaldo no se guardan en texto plano | [LP] | ❓ Pendiente en el backlog |

## 8. Dispositivos

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| DIS-01 | La aplicación se usa a 1920x1080 en el PC de la estación | [LP] | ✅ |
| DIS-02 | El flujo del operario funciona en tablet de 10" (1280x800) | [LP] | ✅ |
| DIS-03 | Ningún cambio para tablet altera la pantalla de 1920x1080 | [LP] | ✅ |
| DIS-04 | La tablet identifica su estación sin depender de una IP fija | [LP] | 💡 NFC, en el backlog |

## 9. Administración de formularios

| Código | Requisito | Fuente | Estado |
|---|---|---|:-:|
| ADM-01 | Crear, editar y enlazar nodos, PAPOs y estaciones en una sola vista | [LP] | 💡 |
| ADM-02 | Crear y editar formularios y sus preguntas sin el Designer | [LP] | 💡 |
| ADM-03 | Relacionar de forma sencilla lo creado en la interfaz con la plantilla del PDF | [LP] | 💡 |

El Charter pedía una vista de administración de estaciones de trabajo. Lo que existe hoy son popups de configuración heredados; ADM-01 la reemplazaría.

## Restricciones

| Código | Restricción |
|---|---|
| R-01 | Ignition 8.1.19 y Jython 2.7. No hay hoja de estilo avanzada ni `requestScan()` |
| R-02 | La base no tiene llaves foráneas: la integridad la cuida el código |
| R-03 | Las preguntas en la base van sin tildes ni ñ |
| R-04 | Los tags viven en el gateway, no en el repo. En local no hay datos de planta |
| R-05 | Se despliega a mano, compartiendo un zip con el proyecto |

## Preguntas abiertas

| ID | Pregunta | Quién decide |
|---|---|---|
| O-01 | ¿Siguen siendo necesarias las alarmas y recordatorios del Charter? No se encontraron en la aplicación | Clarios |
| O-02 | ¿Quedaron aceptados los cálculos pedidos en sitio? Falta revisarlos uno por uno contra las notas de aceptación | Líder |
| O-03 | En Gestión, ¿administrador e integrador deben poder firmar desde cualquier equipo, como en el formulario? | Líder |
| O-04 | ¿Basta con generar el PDF al consultarlo, o se debe archivar uno por turno? | Clarios |
| O-05 | ¿El operario debe ver Tendencias y Análisis Estadístico en su menú, como dice el manual? | Clarios |
| O-06 | ¿Qué rangos llevan los 19 valores de `EA11-1603` 1 h que hoy no se pintan? | Clarios |
| O-07 | ¿Cuál es el nombre oficial de `EA11-1603` y `FU10-0202`? | Clarios |

## Historial

| Fecha | Cambio |
|---|---|
| 2026-12-23 | Primera versión (DOC-001) |
