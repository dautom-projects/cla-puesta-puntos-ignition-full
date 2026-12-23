# Elementos y estados comunes

**Actualizado:** 2026-12-23. El detalle de clases y colores está en [ESTANDAR_DISENO.md](../../.claude/docs/ESTANDAR_DISENO.md) y [OBJETOS_ESTANDAR.md](../../.claude/docs/OBJETOS_ESTANDAR.md); aquí solo lo que ve el usuario.

## Marco de la aplicación

```
┌──────────────────────────────────────────────────────────────┐
│ Header/Header (75 px): logo · nombre · señal · tema · usuario │
├───────────┬──────────────────────────────────────────────────┤
│ Docks/    │ Título de la pantalla (49–50 px)                 │
│ Tree_v2   ├──────────────────────────────────────────────────┤
│ (250 px)  │ Contenido                                        │
└───────────┴──────────────────────────────────────────────────┘
```

| Elemento | Comportamiento |
|---|---|
| Menú | Supervisor: Formularios Puesta Punto, Gestión Formularios, Tendencias, Analisis Estadistico y Gestion Gerencial. Operario: solo el primero. Se navega con doble clic |
| Señal | Latencia entre el equipo y el gateway ("Buena 2 ms") |
| Usuario | Un clic abre el inicio de sesión, o cierra la sesión si ya hay una |
| Tema | `Light` (por defecto) o `Dark`, con su propia paleta |

## Controles de formulario

| Control | Estado | Cómo se ve |
|---|---|---|
| Sección | Cerrada / abierta | Borde azul con fondo blanco / fondo azul con texto blanco |
| Casilla | Sin marcar / marcada | Vacía ("No Cumple") / azul con visto ("Cumple") |
| Numérico | Dentro / fuera de rango | Texto negro / rojo |
| Valor del PLC | Solo lectura | Azul, negrita y centrado |
| Lista | Sin elegir | "Seleccionar" |

## Avisos

| Tipo | Uso | Ejemplo |
|---|---|---|
| Advertencia (naranja) | Confirmar algo que guarda o firma. Botones "No" y "Si" | ![Confirmar](img/popup-confirmar.png) |
| Error | Clave errada, sin permiso, estación no válida | "Estacion no valida" |
| Éxito | Firma o registro hecho | "Firma Exitosa" |

## Tablet (menos de 1300 px de ancho)

- El menú se oculta y se abre con el ícono del encabezado, encima del contenido.
- Filas y controles de al menos 40 px de alto.
- Desde 1300 px todo queda igual que en 1920x1080.
