# Bitácora: feature/ajustes-fo10-0601-te11-0601-gr10-0501

- **Rama:** `feature/ajustes-fo10-0601-te11-0601-gr10-0501`
- **Commit:** el del nombre del zip (último cambio de código: `fad7f2f0`)
- **PR:** pendiente (todavía no se abre el PR a develop)
- **Fecha:** 2026-12-02
- **Base:** producción = develop `2a6ca15e` (PR #13, zip `papo-ajustes-produccion-c0325869-2026-12-02`). Este zip trae solo lo que la rama cambió desde ahí.

## Orden de despliegue

1. **Project Library** (antes que todo lo demás):
   - `papo_core/ui` v1.6.0
   - `papo_core/sign` v1.5.0
   - `papo_core/report` v2.11.0
2. **Vistas:**
   - `Form_TE11-0601_30min`
   - `Form_GR10-0501_start` y `Form_GR10-0501_end`. Van juntas.
   - `Form_CA02-2102_start`, `_30min`, `_SKU` y `_mmto`
   - `Page/Gestion` y `Page/Gestion Gerencia`
3. **Reportes** (`data.bin`): `Clarios/Andina/F&A/FO10-0601` y `Clarios/Andina/F&A/GR10-0501`.
4. **Timer de gateway, a mano en el Designer de producción.** No va en el zip.
   - Ruta: Gateway Events → Timer → nuevo.
   - Nombre: `autoReviewOpenForms`.
   - Delay: 300000 ms, Fixed Delay.
   - Script: `papo_core.sign.autoReviewOpenForms("papo_db")`.
   - Sin este Timer nadie firma a las 3 h, porque Gestión ya no firma.

## Base de datos

Ninguno. Ningún cambio necesita SQL.

## Archivos borrados o renombrados

Ninguno. `Page/Gestion` pierde la propiedad `custom.signature`, pero eso es dentro de su `view.json`; no se borra ningún archivo.

## Entradas

### 2026-12-02 · Quitar la columna "Programa cargado" del PDF de FO10-0601

- **Pedido:** del usuario, sigue al cambio del formulario de Ingreso de Baterías que ya está en producción.
- **Qué cambió:** en la página 1, en la tabla "Reportar en cada ingreso de baterías", se quitó la columna "Programa cargado" (celdas 6132). "Programa a ingresar" (6131) se ensancha y ocupa ese espacio, así que las demás columnas no se mueven. El script de datos no cambia.
- **Archivos:** `com.inductiveautomation.reporting/reports/Clarios/Andina/F&A/FO10-0601/data.bin`

### 2026-12-02 · Quitar la precarga del 30 min de TE11-0601

- **Pedido:** del usuario. Revierte la precarga que entró en producción con el PR #13.
- **Qué cambió:** el onStartup vuelve a ser solo `initialPapoDateTime` + `papo_core.ui.initForm(self)`. El 30 min abre vacío otra vez; Programa, Voltaje, Amperaje y HRDV siguen leyendo el PLC. `prefillLast` queda en `papo_core.ui`, sin uso.
- **Archivos:** `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_TE11-0601_30min/view.json`

### 2026-12-02 · GR10-0501: Equipos y Toma de datos pasan al Fin, con precarga y cálculos

- **Pedido:** del usuario. El inventario y la toma de datos se llenan al final del turno y deben arrancar con lo que quedó en el turno anterior.
- **Equipos y Toma de datos al Fin:** las secciones Equipos (6022-6031) y Toma de datos (6052-6071) salen del Inicio y pasan al Fin, con los mismos `custom.item`. El Inicio vuelve a su onStartup de producción.
- **Precarga en el Fin:** usa `papo_core.ui.carryOver`, que es nueva en v1.6.0. Lee el último Fin o Inicio de la estación.
  - El Inv. Inicial de Tanque de soda 32% y de H2SO4 arranca con el Inv. Final anterior.
  - En los 5 equipos de Toma de datos, la I arranca con la F anterior.
  - Los campos siguen editables.
- **Cálculo de F:** F = I + D, y la F queda bloqueada.
- **Coma decimal:** el Inv. Final y la F aceptan coma decimal ("10,5" cuenta como 10.5). Se calculan con `toDouble`, así que no pierden precisión en valores grandes.
- **PDF:** en la página 2, las celdas de la tabla Consumo (I, F y D) pasan de 26 a 44 de ancho para que no se corten los decimales ("1020.75" salía "1020").
- **Archivos:**
  - `ignition/script-python/papo_core/ui/code.py` (v1.6.0)
  - `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_GR10-0501_start/view.json`
  - `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_GR10-0501_end/view.json`
  - `com.inductiveautomation.reporting/reports/Clarios/Andina/F&A/GR10-0501/data.bin`

### 2026-12-02 · CA02-2102: las preguntas de inspección pasan a campo de texto

- **Pedido:** del usuario. En esa parte el operario debe escribir, no marcar Cumple / No Cumple.
- **Qué cambió:**
  - Los ítems 5404-5425 (22 por vista: CCA, inserto lateral, peso de batería Renault, apariencia, etiquetas, bornes, etc.) pasan de casilla a campo de texto, con el mismo `custom.item` y en el mismo orden.
  - Si no se toca el campo, la respuesta queda vacía; antes era "No Cumple".
  - El campo mide 30 px de alto (38 px en las 6 preguntas de dos líneas) y se ve completo a 1920x1080 y en modo tablet.
  - La casilla "Supervisor" del Inicio (10940) no cambia.
  - El PDF imprime el texto tal cual.
- **Archivos:** `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_CA02-2102_start/view.json`, `Form_CA02-2102_30min/view.json`, `Form_CA02-2102_SKU/view.json` y `Form_CA02-2102_mmto/view.json`

### 2026-12-02 · Revisión automática del supervisor en el gateway (reemplaza la firma "NA")

- **Pedido:** del usuario, tras revisar un historial de Granja con dos firmas "NA Revisado" a las 6:10 AM.
- **Lo que pasaba:** la firma NA la ponía `Page/Gestion` cada minuto.
  - Solo firmaba si había una sesión de Gestión abierta, así que firmaba tarde (a las 6:10, no a las 3 h).
  - Firmaba una vez por cada sesión abierta, de ahí las firmas dobles.
  - "NA" no decía qué había pasado.
- **Qué cambió:**
  - **Nueva `papo_core.sign.autoReviewOpenForms`** (sign v1.5.0), llamada por un Timer de gateway cada 5 min. Marca "Revisado" una sola vez los ciclos "En proceso" sin firma del supervisor 3 h después de su último Inicio. Se atrasa como máximo 5 min.
  - **Lleva al supervisor encargado**, como el cierre automático lleva al operario. El Global ID es el del supervisor elegido en la pregunta "Supervisor" del Inicio, buscado por nombre entre los supervisores de ClariosAD y papo_db_users (los mismos del desplegable).
    - Si el operario no llenó la pregunta, queda "Sin supervisor".
    - Si el nombre no coincide con ningún usuario, queda el nombre tal cual.
  - **No cuenta como firma de nadie:** se guarda como firma del sistema. En el PDF la casilla de firma del supervisor queda en blanco y el historial dice "Revisión automática" en Estado. Gestión Gerencia tampoco la cuenta como firma del supervisor.
  - **Costo bajo:** la consulta lee solo las últimas 48 h, unos 6 ms, y no crece con la tabla.
  - **`papo_core.report` v2.11.0:** el cierre automático se reconoce solo por firma del sistema con estado Finalizado. Sin este cambio, la revisión automática salía como "Cierre automático" en el PDF.
  - **`Page/Gestion`:** se quitó la firma NA (`custom.signature`).
  - **`Page/Gestion Gerencia`:** la revisión automática no cuenta como firma del supervisor.
- **Archivos:**
  - `ignition/script-python/papo_core/sign/code.py`
  - `ignition/script-python/papo_core/report/code.py`
  - `com.inductiveautomation.perspective/views/Page/Gestion/view.json`
  - `com.inductiveautomation.perspective/views/Page/Gestion Gerencia/view.json`
  - Timer de gateway, a mano (paso 4 del orden de despliegue).
- **Verificado en producción (2026-12-02):**
  - En la Script Console, la búsqueda leyó 57 nombres de supervisor de ClariosAD con su Global ID.
  - El Timer revisó el FO10-0601 de Mesas de formación (Inicio 14:30, vencido a las 17:30) a las 17:51:52. Quedó el registro 25974 con `jbandeg` (Guillermo Andres Banderas Ayala) y firma del sistema.

## Contenido del zip

Rutas relativas a `cla-project/`, cada archivo con el `resource.json` de su carpeta:

- `ignition/script-python/papo_core/{ui,sign,report}/code.py`
- `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_TE11-0601_30min/view.json`
- `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_GR10-0501_start/view.json`
- `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_GR10-0501_end/view.json`
- `com.inductiveautomation.perspective/views/Page/Embedded/F&A/Form_CA02-2102_{start,30min,SKU,mmto}/view.json`
- `com.inductiveautomation.perspective/views/Page/Gestion/view.json`
- `com.inductiveautomation.perspective/views/Page/Gestion Gerencia/view.json`
- `com.inductiveautomation.reporting/reports/Clarios/Andina/F&A/{FO10-0601,GR10-0501}/data.bin`
