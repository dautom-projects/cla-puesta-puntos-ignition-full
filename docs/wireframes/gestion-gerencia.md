# Seguimiento General

**Rol:** Gerencia, Supervisor · **Dispositivo:** PC 1920x1080 · **Vista:** `Page/Gestion Gerencia` · **Ruta:** `/manageAdministration` (menú "Gestion Gerencial")
**Imagen:** [`img/gestion-gerencia.png`](img/gestion-gerencia.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Seguimiento General](img/gestion-gerencia.png)

## 1. Para qué es

Muestra cuántos formularios se hicieron en un periodo y cuáles quedaron sin firma del operario o del supervisor.

## 2. Estructura

```
root (columna)
├─ Título 50 px
├─ Filters 50 px: Area · Supervisor · Periodo · Inicio · Fin
└─ Contenido (fila)
   ├─ Formularios Realizados 35 %: ID · Referencia · Nombre · Operador · Supervisor · Fecha
   ├─ Columna 35 %
   │  ├─ Sin Firma Operario 50 %
   │  └─ Sin Firma Supervisor 50 %: ID · Referencia · Nombre · Supervisor · Fecha
   └─ ReportViewer 30 %
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Tres tablas y contadores | Los ciclos con registros en el periodo | `custom.dataReports`: ciclos, firmas y supervisor elegido en el Inicio |
| ID | Número del ciclo | `RegisterCode` |
| Sin firma | Ninguna persona firmó; el rol `SYSTEM` no cuenta | Registros tipo 10 |
| Supervisor (filtro) | Supervisores con formularios en el periodo | La misma consulta |
| Clic en una fila | Genera el PDF | Igual que [Gestión](gestion.md) |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Sin supervisor en el Inicio | "Sin asignar" |
| Sin resultados | Tablas vacías y contadores en 0 |
| Sin fila elegida | Un PDF de otro formulario (`FU10-0202`) en vez del mensaje de selección: BUG-002 |
