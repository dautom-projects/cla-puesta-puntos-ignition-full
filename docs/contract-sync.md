# Contratos que se mueven juntos

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Un contrato es algo que dos piezas dan por hecho sin que nada lo valide. En PAPO casi ninguno falla con un error: falla con un dato que no se guardó o una casilla vacía en el PDF.

## Qué cuenta como contrato aquí

- El `papoItemID`: lo comparten el formulario, la base, el historial y el PDF.
- El nombre de una vista `Form_<referencia>_<tipo>` y su carpeta: el Template arma la ruta con ellos.
- Los nombres `SectionN` y `FlexContainerGroupN`: así encuentra `papo_core` las respuestas.
- Los mensajes de Perspective: `saveDataRoot`, `closeEmbeded`, `refreshTable`, `refreshPreviewTable`, `signOperator`.
- Los textos de estado: "Sin Iniciar", "En proceso", "Revisado", "Finalizado".
- El rol `SYSTEM` en una firma.
- La ruta del reporte: `Clarios/<sitio>/<área>/<referencia>`.

## Si cambias esto, cambia también esto, en el mismo commit

| Cambio | También |
|---|---|
| Agregar una pregunta | `papoitem` + `papoitem_registertype` (SQL) · el campo con su `custom.item` · la casilla en el PDF |
| Quitar una pregunta | El campo · la casilla del PDF. **La fila de `papoitem` se queda:** el historial la usa |
| Cambiar el texto de una pregunta | `papoitem.Description` (SQL) · el texto fijo del PDF, si lo tiene |
| Agregar un tipo de registro a un PAPO | `papoitem_registertype` · la vista `Form_*` · la sección del PDF |
| Agregar un PAPO | `papo`, `nodepapo` (SQL) · vistas · reporte · [form_catalog.md](form_catalog.md) |
| Agregar una estación | `workstation`, `workstationnode` con su IP (SQL) |
| Renombrar un área o cambiar `node.Topic` | Carpeta de vistas · carpeta de reportes · rutas de tags |
| Cambiar la firma de una función de `papo_core` | Todos los que la llaman (ver `ignition-graph`) · [USAGE.md](../.claude/docs/USAGE.md) · la versión en su docstring |
| Cambiar un parámetro de un objeto de `Objects/` | Los formularios que lo usan · [OBJETOS_ESTANDAR.md](../.claude/docs/OBJETOS_ESTANDAR.md) |
| Cambiar un estado o el rol `SYSTEM` | `sign`, `report`, `overview` · Gestión · Seguimiento General · [functional_spec.md](functional_spec.md) |
| Cambiar los horarios o las 3 horas | El evento del gateway · `papo_core.sign` · [functional_spec.md](functional_spec.md) · [papo_requirements.md](papo_requirements.md) |
| Cambiar una tabla | [DATABASE_SCHEMA.dbml](../.claude/docs/DATABASE_SCHEMA.dbml) · [db_schema.md](db_schema.md) |
| Cambiar una pantalla | Su [wireframe](wireframes/README.md) y su captura |
| Cualquier recurso de `cla-project/` | Una fila en [DEPLOY_INVENTORY.md](../.claude/docs/DEPLOY_INVENTORY.md) |
| Algo que nota el usuario | [CHANGELOG.md](../CHANGELOG.md) |
