# Overview Puesta a Punto

**Rol:** Operario, Supervisor · **Dispositivo:** PC 1920x1080 y tablet 1280x800 · **Vista:** `Page/Overview_Papos` · **Ruta:** `/`
**Imagen:** [`img/overview.png`](img/overview.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Overview, supervisor](img/overview.png)

## 1. Para qué es

Es la pantalla de inicio: muestra los formularios disponibles y en qué estado va cada uno, para abrir el que toca.

## 2. Estructura

```
root (columna)
├─ Título 49 px: ícono de inicio + "Overview Puesta a Punto"
├─ Filters 50 px (solo con permisos)
│  └─ Sitio · Area · Estacion · Ref       (Empresa y Linea existen, ocultos)
├─ FlexRepeater (resto, con scroll)
│  └─ Page/Embedded/Embedded_PAPO 431x274, una por formulario y estación
└─ Pie: estación o IP · cuenta por estado
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Lista de tarjetas | Formularios filtrados | Tag `[UNS]Clarios/UI/Views/Overview_Papos/Papos_Info` + `papo_core.overview.getPapoListFiltered` |
| Tarjeta | Referencia, nombre, estado, último registro y hace cuánto, quién lo hizo, ubicación | La misma lista |
| Clic en la tarjeta | Abre el formulario | Navega a `/nodeID/…/papoID/…/workstationID/…/workstationnodeID/…/digitalization` |
| Filtros | Acotan la lista; se combinan | `node`, `workstation`, `papo` |
| Estación del operario | La del equipo | IP de la sesión contra `workstation.IpAddress` |
| Pie | Total, Sin Iniciar, En proceso, Finalizado, Revisado | La lista ya filtrada |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Operario en una estación registrada | Solo sus tarjetas. El pie dice por error "Workstation no registrada" (BUG-004) |
| Operario en un equipo sin registrar | Sin tarjetas; el pie dice "Workstation no registrada, IP: …" ([imagen](img/overview-vacio.png)) |
| Sin sesión | Sin filtros, igual que un operario |
| Tablet | Dos tarjetas por fila, menú oculto y el pie cortado por abajo ([imagen](img/overview-tablet.png)) |

## 6. Preguntas abiertas

- El equipo sin registrar deja casi toda la pantalla en blanco y el aviso va en letra pequeña al pie. ¿Conviene un mensaje visible? (en el [backlog](../backlog.md))
