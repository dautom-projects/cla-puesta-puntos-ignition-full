# US-02 — Firmas

**Funciones:** FR-003, FR-004 · **Estado:** 🚀 En producción

## Contexto

El formato en papel lleva dos firmas. La del supervisor tiene valor solo si estuvo en la estación, y pedirla no puede obligar al operario a cerrar su sesión.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-02.1 | operario | firmar al terminar el turno | cerrar mi formulario y dejarlo listo para el siguiente | Alta |
| US-02.2 | supervisor | firmar en el equipo del operario con mi usuario | validar en sitio sin cerrar su sesión | Alta |
| US-02.3 | supervisor | firmar desde Gestión | revisar el PDF y firmar en el mismo lugar | Media |
| US-02.4 | calidad | que nadie firme por otra estación | que la firma pruebe presencia en el sitio | Alta |
| US-02.5 | administrador | firmar sin restricción de equipo | resolver casos especiales | Baja |

## Aceptación

- **US-02.1:** *Dado* un ciclo en proceso, *cuando* el operario firma y confirma, *entonces* el ciclo queda "Finalizado" y la tarjeta vuelve a "Sin Iniciar".
- **US-02.2:** *Dada* una sesión de operario, *cuando* un supervisor se autentica en el popup, *entonces* la firma queda a su nombre y el operario sigue en su sesión. *Excepción:* con clave errada o sin el rol, no firma y dice por qué.
- **US-02.4:** *Dado* un supervisor en otro equipo, *cuando* intenta firmar, *entonces* se rechaza con "No se encuentra en la estacion de trabajo correspondiente".
- **Todas:** *Dado* un ciclo ya firmado por el supervisor, *cuando* se intenta de nuevo, *entonces* dice que ya está firmado y no se crea otra firma.

## Conversación

- El nombre de quien firma sale en el PDF, no su usuario.
- La hora de la firma es la del gateway, no la del equipo.
- Queda por decidir si en Gestión el administrador y el integrador deben poder firmar desde cualquier equipo (O-03).
