# Backlog

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Lo que falta por decidir o hacer, ordenado por prioridad. Los pendientes técnicos de detalle, formulario por formulario, siguen en [`.claude/docs/BACKLOG.md`](../.claude/docs/BACKLOG.md).

> Las prioridades y tamaños son una propuesta del 2026-12-23. El líder las confirma.

**Tamaño:** S hasta un día · M hasta una semana · L más

## P1 — Conviene hacerlo pronto

### Contraseñas de respaldo en texto plano
**Tamaño:** M · **Origen:** revisión del proyecto · **Requisito:** ACC-04
Los usuarios de `papo_db_users` tienen la contraseña legible en la base. Hay que pasarlas a hash. BCrypt no sirve con el modo manual de la fuente de usuarios de Ignition.

### Restringir Gestión y Seguimiento General
**Tamaño:** S · **Origen:** BUG-001 · **Requisito:** GES-06
Que las páginas comprueben el permiso y no solo el menú.

### Ítems guardados más de una vez en el mismo registro
**Tamaño:** M · **Origen:** QA de la estandarización
Algunos formularios guardan el mismo ítem varias veces (por ejemplo `EA11-2201` 2 h y `RE11-0101` Fin) y uno, `EJ11-0101` 1 h, no guarda ninguno. La lista está en el backlog técnico.

## P2 — Mejora clara

### Módulo de administración y editor de formularios
**Tamaño:** L · **Origen:** solicitud del líder · **Historia:** [US-06](user_stories/US-06_administracion.md) · **Estado:** presupuestado, sin aprobar
Dos vistas para configurar la planta y crear formularios sin el Designer.

### Corregir el pie del Overview
**Tamaño:** S · **Origen:** BUG-004
Además, dar un mensaje visible al equipo que de verdad no está registrado: hoy la pantalla queda en blanco.

### PDF inicial de Seguimiento General
**Tamaño:** S · **Origen:** BUG-002

### Compuertas automáticas en cada PR
**Tamaño:** M · **Origen:** DOC-001
GitHub Actions con JSON válido, papo-lint, SQL en ASCII y búsqueda de secretos. Ver [devops_pipeline.md](devops_pipeline.md).

### Llevar el Timer de revisión al repo y quitar los que sobran
**Tamaño:** S · **Origen:** DOC-001
`claude-code-sync` no funciona en 8.1.19 y hay un simulador de tags de `MZ07-0101`. Confirmar antes si producción los tiene.

### Identificar la estación sin IP fija
**Tamaño:** L · **Origen:** modo tablet · **Requisito:** DIS-04
NFC u otro medio para que una tablet cambie de estación.

### Estado de carga y mensaje de "sin dato"
**Tamaño:** S · **Origen:** wireframes
El pie del Overview se corta en tablet. Un tag en mala calidad se ve como Cpk 0. Tendencias muestra textos en inglés montados cuando no hay variables.

## P3 — Cuando se pueda

### Limpiar lo que no se usa
**Tamaño:** M · **Origen:** inventario
Vistas huérfanas, copias de Cubiertas y POLY, formularios `… D`, bindings `yieldCalc` deshabilitados (60 vistas) y clases rotas. **No se borra nada sin la lista aprobada por el líder.**

### Una consulta por formulario para las preguntas
**Tamaño:** M · **Origen:** estandarización
Hoy cada pregunta hace su propia consulta. Las funciones para agruparlas ya existen.

### Firmas del Template en `papo_core`
**Tamaño:** M · **Origen:** estandarización
`Page/Digitalizacion_Template` todavía tiene su propia copia de la lógica de firma.

### Actualizar el manual de usuario
**Tamaño:** M · **Origen:** DOC-001
El v8 muestra la tabla y el formulario lado a lado, y dice que el operario ve Tendencias y Análisis Estadístico.

### Limpieza de nombres en ClariosAD
**Tamaño:** S · **Origen:** revisión del proyecto
Nombres con dobles espacios. Depende de Clarios.
