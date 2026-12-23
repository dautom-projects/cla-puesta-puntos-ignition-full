# US-01 — Captura de registros

**Funciones:** FR-001, FR-002 · **Estado:** 🚀 En producción

## Contexto

El operario tiene que registrar los controles de su máquina varias veces por turno, con la máquina andando. Lo que más importa es que encuentre su formulario sin buscar y que no pierda lo que escribió.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-01.1 | operario | ver solo los formularios de mi estación al entrar | no equivocarme de formulario ni perder tiempo buscando | Alta |
| US-01.2 | operario | elegir el tipo de registro que toca y ver solo sus preguntas | llenar lo que corresponde a ese momento del turno | Alta |
| US-01.3 | operario | que los valores del PLC ya vengan puestos | no copiarlos a mano | Alta |
| US-01.4 | operario | ver lo que ya registré en el turno | saber qué falta y comparar con la hora anterior | Media |
| US-01.5 | operario | indicar qué supervisor está en el turno | que quede claro quién debe revisar | Media |
| US-01.6 | operario | usar la aplicación en una tablet | registrar al lado de la máquina | Media |
| US-01.7 | supervisor | ver los formularios de todas las estaciones con filtros | apoyar a cualquier línea | Media |

## Aceptación

- **US-01.1:** *Dado* un equipo registrado como estación, *cuando* el operario entra, *entonces* ve una tarjeta por cada formulario de esa estación y ningún otro. *Excepción:* si el equipo no está registrado, la pantalla lo dice con la IP.
- **US-01.2:** *Dado* un formulario abierto, *cuando* guarda y confirma, *entonces* queda un solo registro y aparece una columna nueva en la tabla. *Excepción:* si cancela, no se guarda nada.
- **US-01.3:** *Dado* un valor del PLC, *cuando* se guarda, *entonces* el registro tiene el valor que se veía en pantalla.
- **US-01.4:** *Dado* un formulario que se cierra y se vuelve a abrir, *entonces* la tabla muestra los datos más recientes.
- **US-01.6:** *Dada* una tablet a 1280x800, *entonces* todos los controles se pueden tocar y ningún campo queda tapado.

## Alcance implícito

| Decisión | En este caso | Va en |
|---|---|---|
| Identidad de la estación | La IP del equipo | [architecture.md](../architecture.md) |
| Concurrencia | Un PC por estación: no hay dos sesiones llenando el mismo formulario | [decision-log.md](../decision-log.md) |
| Datos incompletos | Se puede guardar con preguntas sin responder | [functional_spec.md](../functional_spec.md) |
