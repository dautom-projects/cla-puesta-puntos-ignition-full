# US-05 — Tendencias y análisis estadístico

**Funciones:** FR-009, FR-010 · **Estado:** 🚀 En producción

## Contexto

Los valores que se registran sirven para ver cómo se comporta el proceso, no solo para cumplir con el formato.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-05.1 | procesos | ver juntas las variables de un formulario en el tiempo | detectar una desviación | Alta |
| US-05.2 | procesos | descargar esas variables a Excel | analizarlas por fuera | Media |
| US-05.3 | calidad | ver Cpk y Ppk con sus límites | saber si el proceso es capaz | Alta |

## Aceptación

- **US-05.1:** *Dada* un área, *cuando* se marcan variables, *entonces* cada una aparece en la gráfica con su color.
- **US-05.2:** *Dadas* variables en la gráfica, *cuando* se descarga, *entonces* el archivo trae una columna de fecha y una por variable. *Excepción:* sin variables, avisa y no descarga.
- **US-05.3:** *Dado* un formato, *entonces* se ven sus referencias, los límites y los medidores.

## Conversación

- El manual dice que el operario consulta estas dos pantallas; hoy no están en su menú (O-05).
- En el gateway local no hay datos de planta: estas pantallas solo se prueban completas en producción.
