# Changelog

Cambios que nota quien usa la aplicación, por entrega. La fecha es la del paso a `main` (en 1.1.0, la de sus notas de versión). El detalle por recurso está en `.claude/docs/DEPLOY_INVENTORY.md`; el de cada tarea, en `docs/completed_development.md`.

Las entregas anteriores a este archivo se reconstruyeron de los PR a `main` y de las notas de versión entregadas a Clarios.

## [Sin publicar]

- Documentación base del proyecto (DOC-001). Sin cambios en la aplicación.

## 2026-12-02 — Revisión automática, tablet y ajustes de producción

- Un formulario sin firma del supervisor 3 horas después del Inicio queda "Revisado" automáticamente, con el supervisor elegido en el Inicio. Ya no depende de que alguien tenga abierta la Gestión.
- La revisión automática no cuenta como firma: esos formularios siguen saliendo en "Sin Firma Supervisor".
- Modo tablet (1280x800): menú oculto, filas y controles de tamaño táctil.
- Indicador de señal en el encabezado.
- FO10: la referencia se elige de una lista.
- Al reabrir un formulario, los datos salen actualizados.

## 2026-11-13 — Formularios estandarizados y reportes nuevos

- Todos los formularios usan los mismos campos, colores y secciones.
- El PDF sale solo con los registros de la estación elegida.
- Seguimiento General: filtros por área y supervisor, y tablas de formularios sin firma.
- Correcciones de preguntas repetidas, casillas vacías y textos cortados en formularios y reportes.

## 1.1.0 — 2026-03-13

- Campo para el supervisor en el Inicio de turno.
- Botón "Firma Supervisor" dentro del formulario.
- Exportar a Excel desde Tendencias.
- Ajuste de unidades en Cpk y Ppk; turnos nombrados 1, 2 y 3.

## 1.0 — 2025-10-24

- Primera versión: formularios, firma del operario, gestión con PDF, tendencias y análisis estadístico.
