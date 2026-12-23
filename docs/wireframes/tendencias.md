# Tendencias

**Rol:** Supervisor, procesos · **Dispositivo:** PC 1920x1080 · **Vista:** `Node/MixingDashboard/Mixing Trend/MixingProcessTrend` · **Ruta:** `/trend`
**Imagen:** [`img/tendencias.png`](img/tendencias.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Tendencias](img/tendencias.png)

## 1. Para qué es

Grafica en el tiempo las variables de los formularios de un área y permite descargarlas a Excel.

## 2. Estructura

```
root (columna)
├─ Título 50 px
├─ Filters 50 px: Area · Descargar Excel
└─ Contenido (fila)
   ├─ LineRepeater 20 %: línea ▸ formulario ▸ variables con su color
   └─ Power Chart 80 %
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Líneas y variables | Las del área elegida | Tags del proveedor `[UNS]` |
| Marcar una variable | La agrega a la gráfica | Curvas del Power Chart sobre el historiador |
| Descargar Excel | Una columna de fecha y una por variable | Historia de las curvas en el rango de la gráfica, sin agrupar |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Sin variables | "Please select a tag" en la gráfica; al descargar, "No hay variables configuradas en el PowerChart" |
| Línea sin variables | Solo el nombre de la línea |
| Variable marcada sin datos | Gráfica vacía y "No Trend Data Source available" (así se ve en el gateway local) |

## 6. Preguntas abiertas

- Los mensajes de la gráfica salen en inglés y se montan uno sobre otro cuando no hay variables.
- La vista conserva la ruta y el nombre de un tablero de mezclado. Renombrarla cambia la página: evaluarlo si se toca.
