# Gestión de formularios

**Rol:** Supervisor · **Dispositivo:** PC 1920x1080 · **Vista:** `Page/Gestion` · **Ruta:** `/manage`
**Imagen:** [`img/gestion.png`](img/gestion.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Gestión](img/gestion.png)

## 1. Para qué es

Busca los formularios registrados, muestra su PDF y permite que el supervisor los firme.

## 2. Estructura

```
root (columna)
├─ Título 50 px
├─ Filters 50 px: Area · Linea · Formulario · Periodo · Inicio · Fin · Firmar
└─ Contenido (fila)
   ├─ Table 50 %: Estado · Usuario · Linea · Puesta Punto · Formato · Estacion · Fecha
   └─ ReportViewer 50 %
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Tabla | Un ciclo por fila, con su último estado | `sql.getRegisterHistory(nodo, papo, inicio, fin)` |
| Periodo | Turno 1, 2 o 3, Día Anterior, Día Actual, Semana, Mes, Personalizado | Calcula Inicio y Fin; el fin avanza una vez por minuto |
| Clic en una fila | Genera el PDF | Ruta `<empresa>/<sitio>/<área>/<referencia de la base>` y parámetros `nodeID`, `papoID`, `registerCode`, `workstationNodeID` |
| Firmar | Comprueba rol (`Supervisor_PAPO` o `Administrator`), estado y estación; confirma y firma la fila | `papo_core.sign.signSupervisorFromSelection` |
| Visor | Páginas, zoom, descargar y abrir aparte | Ignition |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Sin fila elegida | "Seleccione un registro en la tabla" en el visor |
| Sin resultados | Tabla vacía, sin mensaje |
| Finalizado | Fila en verde |
| Ya firmado, sin permiso u otra estación | Un aviso con la razón |
