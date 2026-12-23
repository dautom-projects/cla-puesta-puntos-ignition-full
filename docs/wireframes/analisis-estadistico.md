# Análisis Estadístico

**Rol:** Supervisor, calidad · **Dispositivo:** PC 1920x1080 · **Vista:** `Page/CP-pk` · **Ruta:** `/cpk`
**Imagen:** [`img/analisis-estadistico.png`](img/analisis-estadistico.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Análisis Estadístico](img/analisis-estadistico.png)

## 1. Para qué es

Muestra el comportamiento de las variables de un formato frente a sus límites, y su capacidad (Cpk) y desempeño (Ppk).

## 2. Estructura

```
root (columna)
├─ Título 49 px
├─ Filters 50 px: Empresa · Sitio · Area · Linea · Formato
└─ Contenido (fila)
   ├─ ReferenceRepeater 20 %: referencias del formato
   ├─ PowerChart 60 %
   └─ Medidores 20 %: Cpk y Ppk por variable
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Filtros | En cascada | `node`, `papo` |
| Referencias y medidores | Un medidor por instancia, con sus límites | Tags `[UNS]<ruta del nodo>/UI/<formulario>/CPK/…`: `CpK`, `PpK`, `LSL`, `USL`, `SP` |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Filtros incompletos | El panel izquierdo pide el siguiente: "Seleccione Area", "Seleccione formato" |
| Sin tags de la línea | Panel y medidores vacíos (así se ve en el gateway local) |
| Tag en mala calidad | El medidor muestra 0 |

## 6. Preguntas abiertas

- Un tag en mala calidad se muestra como 0, igual que un proceso incapaz. ¿Debería decir "sin dato"?
- La ruta de los tags se arma cambiando nombres a mano (por ejemplo `F&A` → `FA`): una línea nueva puede quedar sin datos.
