# Catálogo de formularios

**Mantiene:** el PM · **Generado:** 2026-12-23, de la base de pruebas (`papo`, `nodepapo`, `papoitem_registertype`) y de las vistas del repo

> Producción puede tener asignaciones de nodo distintas. Ante la duda, manda la base de producción.

**Cómo leerlo**

- **Registros:** los tipos de registro con preguntas en la base. El formulario muestra un botón por cada uno.
- **Ítems:** preguntas del PAPO. Un clon muestra las de su base.
- **Base:** si es un clon, el PAPO del que toma preguntas y PDF (`MasterPapoID`).
- **Vistas:** variantes `Form_<referencia>_<tipo>` en el repo, sin pilotos. Todas las referencias tienen PDF.
- `SKU` = cambio de referencia · `Mmto` = después de mantenimiento.

Las vistas están en `cla-project/com.inductiveautomation.perspective/views/Page/Embedded/<área>/` y los PDF en `cla-project/com.inductiveautomation.reporting/reports/Clarios/<sitio>/<área>/`.

### Andina/Ensamble (11)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| EA11-0901 | Linea automatica | Linea 1 | Inicio, 1 h, 30 min, 4 h, Fin | 148 | — | 6 |
| EA11-1101 | Control proceso ensobradora Henderman | Linea 4 > Ensobradora y COS; Linea 1 > Ensobradora; Linea 2 > Ensobradora | Inicio, 1 h, Fin | 58 | — | 3 |
| EA11-1201 | Control proceso COS | Linea 3; Linea 2 > COS | Inicio, 1 h, 2 h, Fin | 31 | — | 4 |
| EA11-1501 | PUESTA A PUNTO PROBADOR DE CORTO Y SOLDADOR DE PUNTO | Linea 2 > Soldador,Termosellado y borneado | Inicio, 1 h, 2 h, 30 min | 46 | — | 5 |
| EA11-1601 | Puesta a punto probador de corto y soldador de punto | Linea 2 > Soldador,Termosellado y borneado | Inicio, 1 h, 2 h, 4 h, SKU, Fin | 58 | — | 6 |
| EA11-1603 | NOmbre pendiente | Linea 4 > Ensobradora desacoplada | Inicio, 1 h, Fin | 46 | — | 3 |
| EA11-2201 | Control proceso COS | Linea 1 > COS; Linea 4 > Ensobradora y COS | Inicio, 1 h, 2 h, Fin | 43 | — | 4 |
| EA11-2501 | Probador de corto y soldador de punto | Linea 4 > Soldador de punto y Probador de corto | Inicio, 1 h, 2 h, 30 min, Fin | 48 | — | 5 |
| EA11-2601 | Soldador, probador de corto y hotmelt | Linea 4 > Soldador de punto y Probador de corto | Inicio, 1 h, 2 h, Fin | 35 | — | 4 |
| EA11-4101 | Hoja control proceso borneado automatico eberle | Linea 4 > Termoselladora y Probadora de fugas | Inicio, 1 h, 2 h, SKU, Fin | 42 | — | 5 |
| EA11-4200 | Termoselladora Moojin y probadora de fugas | Linea 4 > Termoselladora y Probadora de fugas | Inicio, 1 h, 2 h, Mitad, Fin | 53 | — | 5 |

### Andina/F&A (20)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| AC10-0201 | Volcadora, Llenadora Final y Taponado | Terminado > Llenadora final, volcadora y taponado | Inicio, 30 min, SKU, Mmto, Fin | 88 | — | 7 |
| AC10-0202-HD | Alimentacion y Llenado Inicial | Llenadoras iniciales 2 | Inicio, 30 min, SKU, Mmto, Fin | 57 | AC10-0202 | 5 |
| AC10-0202-SLI | Alimentacion y Llenado Inicial | Llenadoras iniciales 1 | Inicio, 30 min, SKU, Mmto, Fin | 57 | AC10-0202 | 5 |
| AC10-0301 | Cobra | Terminado > Cobra | Inicio, SKU, Mmto, Fin | 43 | — | 4 |
| AC10-0501 | Etiquetado y Decorado de Baterias | Terminado > Decorado y etiquetado | Inicio, 30 min, SKU, Mmto, Fin | 45 | — | 5 |
| AC10-0801 | Codificado de Baterias | Terminado > Codificador; Linea auxiliar | Inicio, 30 min, SKU, Mmto, Fin | 45 | — | 5 |
| AC10-1003 | Primera y Ultima Pieza Arrumado | Terminado > EDDI y arrumado; Linea auxiliar | Inicio, 30 min, SKU, Mmto, Fin | 36 | — | 5 |
| AC10-1101 | Termoencogible | Linea auxiliar; Terminado > Termoencogible | Inicio, 30 min, SKU, Mmto, Fin | 43 | — | 5 |
| AC10-1801 | Cepillado de Bornes, Prueba de Voltage-HRDV y Probador de Fugas y Lavadora | Terminado > Multitester y Lavadora; Linea auxiliar | Inicio, 30 min, SKU, Mmto, Rechazos, Fin | 84 | — | 6 |
| CA02-2102 | Estacion EDDI | Linea auxiliar > Arrumado, termoencogible y EDDI; Terminado > EDDI y arrumado | Inicio, 30 min, SKU, Mmto, Fin | 55 | — | 5 |
| CG10-0101 | Alimentacion y Llenado Inicial | Llenadoras iniciales 2 > PC | Inicio, Item, Fin | 12 | — | 3 |
| FO10-0100 | Registro de Baterias Ingresadas a Formacion | Formacion > Controlador mesas de formacion | Inicio, Ingreso, Fin | 37 | — | 3 |
| FO10-0601 | Control de Ingreso a Formacion | Formacion > Salida mesas de formacion | Inicio, Ingreso, Fin | 40 | — | 3 |
| FO10-1701 | Mesas de Formacion | Formacion > Salida mesas de formacion | Inicio, Salida, Fin | 33 | — | 3 |
| FO10-1701-1 | Boosteo | Formacion > Control boosteo | Inicio, Fin | 11 | — | 2 |
| GR10-0501 | Granja de Acidos | Granja de acidos | Inicio, Fin | 253 | — | 2 |
| PT11-0104 | Descargue de Acido Sulfurico | Granja de acidos | Inicio, Fin | 38 | — | 2 |
| TE11-0401 | Formato de conteo de defectos al ingreso de llenadora | Formacion | Defectos, Fin | 6 | — | 2 |
| TE11-0601 | PARD, Pulidora de Bornes y Descarga Estatica Linea Auxiliar | Linea auxiliar > PARD Linea Auxiliar y codificado | Inicio, 30 min, SKU, Rechazos, Fin | 47 | — | 5 |
| TE11-2601 | TBS Linea Auxiliar | Linea auxiliar > TBS Linea auxiliar | Inicio, Fin | 45 | — | 2 |

### Andina/Metalurgia (9)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| FU10-0202 | Nombre pendiente | Fundicion | Inicio, Diario, Hallazgo, Fin | 49 | — | 4 |
| FU11-0101 | Hornos rotatorios | Fundicion | Inicio, Fin | 169 | — | 2 |
| PA11-0301 | Planta de tratamiento de aguas residuales industriales PTARI | Plantas de aguas | Inicio, Fin | 40 | — | 2 |
| PA11-0401 | Tratamiento de aguas residuales domesticas | Plantas de aguas | Inicio, Fin | 20 | — | 2 |
| RE10-0102 | Lista de chequeo crisoles-refinacion | Refinacion | Inicio, Fin | 46 | — | 2 |
| RE11-0101 | Maquina lingoteadora y celda robotica, registro de peso de arrumes por colada | Refinacion | Inicio, Fin | 166 | — | 2 |
| SO02-1006 | Check list interno equipo montacargas | Fundicion | Inicio, Hallazgo, Fin | 46 | — | 3 |
| TR11-0101 | Triturado en el autonomo | Triturado | Inicio, Diario, Fin | 174 | — | 3 |
| TR11-0102 | TRITURADO INICIO DE TURNO | Triturado | Inicio, Diario, Fin | 27 | — | 2 |

### Andina/Metalurgia / Andina/OREC (1)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| SO02-4502 | Check list diario de puente gruas y polipastos | Fundicion; Refinacion; Triturado; Rejilladora; Rejilladora > Rejilla 1; Rejilladora > Rejilla 7 | Inicio, Hallazgo, Fin | 36 | — | 3 |

### Andina/OREC (28)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| CI11-0101 | Maquina de cinta | Reactores | Inicio, Fin | 27 | — | 2 |
| CU11-0101 | Camaras de Curado | Camara | Inicio, Fin | 23 | — | 2 |
| EC07-0101 | Control de proceso empaste COMINCO | ME Cominco | Inicio, 1 h, Barcada, Fin | 30 | — | 4 |
| EC11-0101 | Linea Empaste Cominco | ME Cominco | Inicio, Fin | 20 | — | 2 |
| EJ07-0101 | Control de Proceso Empastado por Orificio JCI | JCI | Inicio, Barcada, Fin | 22 | — | 3 |
| EJ11-0101 | Empastadora JCI | JCI | Inicio, 1 h, Fin | 31 | — | 3 |
| EJ11-0102 | Cortadora y Apilado JCI | JCI | Inicio, Fin | 15 | — | 2 |
| MZ07-0101 | Control de Proceso Mezcladora (Preparacion de Pasta) | Mezclado | Inicio, 30 min, Fin | 37 | — | 3 |
| MZ11-0101 | Mezcladoras | Mezclado | Inicio, 4 h, Fin | 18 | — | 3 |
| PO07-0101 | Reporte de Produccion Planta de Oxido | Reactores; Reactores > Reactor 1 | Inicio, Paro | 54 | — | 2 |
| PO11-0101-1 | Planta de Oxido - Reactor 1 | Reactores > Reactor 1 | Inicio, Fin | 21 | PO11-0101 | 2 |
| PO11-0101-2 | Planta de Oxido - Reactor 2 | Reactores > Reactor 2 | Inicio, Fin | 21 | PO11-0101 | 2 |
| PO11-0101-3 | Planta de Oxido - Reactor 3 | Reactores > Reactor 3 | Inicio, Fin | 21 | PO11-0101 | 2 |
| PO11-0101-4 | Planta de Oxido - Reactor 4 | Reactores > Reactor 4 | Inicio, Fin | 21 | PO11-0101 | 2 |
| RJ07-0101 | Carta de Control de Rejillas | Rejilladora | Inicio, SKU, Fin | 59 | — | 3 |
| RJ11-0101 | Rejilladoras | Rejilladora | Inicio, Fin | 34 | — | 0 |
| RJ11-0101-1 | Rejilladoras - Rejilla 1 | Rejilladora > Rejilla 1 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-10 | Rejilladoras - Rejilla 10 | Rejilladora > Rejilla 10 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-11 | Rejilladoras - Rejilla 11 | Rejilladora > Rejilla 11 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-12 | Rejilladoras - Rejilla 12 | Rejilladora > Rejilla 12 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-2 | Rejilladoras - Rejilla 2 | Rejilladora > Rejilla 2 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-3 | Rejilladoras - Rejilla 3 | Rejilladora > Rejilla 3 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-4 | Rejilladoras - Rejilla 4 | Rejilladora > Rejilla 4 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-5 | Rejilladoras - Rejilla 5 | Rejilladora > Rejilla 5 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-6 | Rejilladoras - Rejilla 6 | Rejilladora > Rejilla 6 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-7 | Rejilladoras - Rejilla 7 | Rejilladora > Rejilla 7 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-8 | Rejilladoras - Rejilla 8 | Rejilladora > Rejilla 8 | Inicio, Fin | 34 | RJ11-0101 | 2 |
| RJ11-0101-9 | Rejilladoras - Rejilla 9 | Rejilladora > Rejilla 9 | Inicio, Fin | 34 | RJ11-0101 | 2 |

### Pacifico/General (3)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| PL11-0101-CA | Puesta a punto de proceso de inyeccion - CAJA | Cajas | Inicio | 115 | — | 1 |
| PL11-0101-CU | Puesta a punto de proceso de inyeccion - CUBIERTAS | Cubiertas | Inicio | 105 | — | 1 |
| PL11-0101-S&A | Puesta a punto de proceso de inyeccion - SOBRECUBIERTA Y ACCESORIOS | Sobrecubiertas | Inicio | 161 | — | 1 |

### Sin nodo (2)

| Referencia | Nombre | Nodo | Registros | Ítems | Base | Vistas |
|---|---|---|---|:-:|---|:-:|
| AC10-0202 | Alimentacion y Llenado Inicial |  | Inicio, 30 min, SKU, Mmto, Fin | 57 | — | 8 |
| PO11-0101 | Planta de Oxido |  | Inicio, Fin | 21 | — | 0 |

## Casos particulares

| Caso | Qué pasa |
|---|---|
| `PO11-0101` y `RJ11-0101` | Son bases: no tienen vista propia. Se usan sus clones por reactor y por rejilla |
| `AC10-0202` | Es base de `-HD` y `-SLI`; conserva vistas propias, pero no está asignada a un nodo |
| `EA11-1603` y `FU10-0202` | Su nombre en la base sigue siendo "Nombre pendiente" (ver [bug_log.md](bug_log.md), BUG-003) |
| `CG10-0101` | En la base de pruebas está en un nodo llamado "PC" bajo Llenadoras iniciales 2 |
| `PL11-0101-CA`, `-CU`, `-S&A` | Hay vistas en `General/`, `Cubiertas/` y `POLY/`. La aplicación abre las de `General/` |
| `F&A/Form_* D`, `F&A/Form__end`, `OREC/Form_RJ07_0101_*` | Vistas sin uso conocido: la aplicación no arma esas rutas. No se borran sin decisión del líder |
