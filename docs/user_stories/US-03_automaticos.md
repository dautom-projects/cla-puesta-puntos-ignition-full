# US-03 — Cierre y revisión automáticos

**Funciones:** FR-005, FR-006 · **Estado:** 🚀 En producción

## Contexto

Un formulario olvidado bloquea al turno siguiente: sus registros quedarían mezclados con los del turno anterior. Y un supervisor que no pasa a firmar no puede detener la operación.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-03.1 | operario que entra | encontrar el formulario limpio aunque el turno anterior no lo cerró | empezar mi propio registro | Alta |
| US-03.2 | operario que sale | tener unos minutos después del cambio de turno | firmar yo y no el sistema | Media |
| US-03.3 | operario | que el formulario siga aunque el supervisor no firme | no detener el trabajo | Alta |
| US-03.4 | gerencia | distinguir lo que firmó una persona de lo que cerró el sistema | hacer seguimiento a quien no firmó | Alta |
| US-03.5 | Granja de ácidos y Metalurgia | que mis formularios no se cierren al cambiar el turno | llevar procesos de varios turnos | Alta |

## Aceptación

- **US-03.1:** *Dado* un ciclo del turno anterior sin firma, *cuando* son las 06:10, 14:10 o 22:10, *entonces* queda cerrado y hay uno nuevo.
- **US-03.2:** *Dado* un ciclo que empezó en los 10 minutos después del cambio, *cuando* corre el cierre, *entonces* sigue abierto.
- **US-03.3:** *Dado* un Inicio de hace más de 3 horas sin firma del supervisor, *cuando* corre la revisión, *entonces* queda "Revisado" una sola vez. *Excepción:* si el supervisor firmó antes, no pasa nada.
- **US-03.4:** *Dado* un ciclo cerrado o revisado por el sistema, *entonces* aparece en "Sin Firma Operario" o "Sin Firma Supervisor".
- **US-03.5:** *Dado* un ciclo de esas áreas, *cuando* cambia el turno, *entonces* sigue abierto.

## Alcance implícito

| Decisión | En este caso | Va en |
|---|---|---|
| Dónde corre | En el gateway, aunque no haya ninguna pantalla abierta | [architecture.md](../architecture.md) |
| A nombre de quién | Cierre: último operario. Revisión: supervisor elegido en el Inicio. Los dos con rol `SYSTEM` | [db_schema.md](../db_schema.md) |
