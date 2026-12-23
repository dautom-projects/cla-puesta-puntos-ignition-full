# US-04 — Gestión, seguimiento y PDF

**Funciones:** FR-007, FR-008, FR-011 · **Estado:** 🚀 En producción

## Contexto

Para una auditoría hay que encontrar un formulario de una fecha y mostrar su formato oficial. En el día a día, hay que saber qué quedó sin firma y de quién era.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-04.1 | supervisor | buscar por área, línea, formulario y periodo | encontrar un registro en segundos | Alta |
| US-04.2 | supervisor | ver el PDF al elegir una fila | revisar antes de firmar | Alta |
| US-04.3 | calidad | descargar el PDF con el formato oficial | entregarlo en una auditoría | Alta |
| US-04.4 | gerencia | ver lo realizado y lo que quedó sin firma | hacer seguimiento por área y supervisor | Alta |

## Aceptación

- **US-04.1:** *Dado* el turno 1, que empieza a las 22:00, *cuando* se elige "Día Actual", *entonces* incluye los registros desde las 22:00 del día anterior.
- **US-04.2:** *Dadas* dos estaciones con el mismo formulario, *cuando* se elige una fila, *entonces* el PDF solo trae los registros de esa estación.
- **US-04.3:** *Dado* un ciclo guardado, *entonces* cada respuesta está en su casilla del PDF y ninguna casilla imprime "None".
- **US-04.4:** *Dado* un supervisor elegido, *entonces* las tres tablas y sus contadores muestran solo lo suyo.
