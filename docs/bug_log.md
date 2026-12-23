# Bug log

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Más reciente primero. Un bug entra aquí cuando se confirma, con su causa si se conoce. Los errores que ya venían en los formularios originales y en los reportes están en [`.claude/docs/BACKLOG.md`](../.claude/docs/BACKLOG.md); aquí no se repiten.

**Prioridad:** P0 la planta no puede trabajar · P1 dato o firma incorrectos · P2 confunde o estorba · P3 cosmético

## Abiertos

### BUG-004 — El pie del Overview dice "no registrada" cuando sí encontró la estación (P2, Abierto)

- **Encontrado:** 2026-10-29; confirmado en el código el 2026-12-23
- **Síntoma:** en una estación válida, el operario lee "Workstation no registrada, IP: 16". El 16 es el ID de la estación, no una IP.
- **Causa:** en `Page/Overview_Papos`, el transform de la etiqueta muestra "WorkstationId" solo si el valor es 0 y el aviso de error para cualquier otro.
- **Arreglo propuesto:** mostrar el aviso solo si el valor es un texto (la IP) o -1.

### BUG-003 — Dos formularios con nombre provisional (P3, Abierto)

- **Encontrado:** 2026-12-23
- **Síntoma:** `EA11-1603` se llama "NOmbre pendiente" y `FU10-0202` "Nombre pendiente" en las tarjetas y en Gestión.
- **Causa:** `papo.Description` nunca se completó en la base de pruebas. Falta revisar producción.
- **Bloqueado por:** el nombre oficial (O-07 en [papo_requirements.md](papo_requirements.md)).

### BUG-002 — Seguimiento General abre con un PDF que nadie eligió (P2, Abierto)

- **Encontrado:** 2026-12-23
- **Síntoma:** al entrar, el visor muestra un `FU10-0202` con datos viejos en vez de "Seleccione un registro en la tabla".
- **Causa probable:** la vista quedó guardada con `custom.path` = `Clarios/Andina/Metalurgia/FU10-0202`. Sin fila elegida el binding no corre (`waitOnAll`) y se queda ese valor. En Gestión el valor guardado es `Default` y funciona bien.
- **Arreglo propuesto:** guardar `custom.path` en `Default`, como en Gestión.

### BUG-001 — Gestión y Seguimiento General abren sin ser supervisor (P2, Abierto)

- **Encontrado:** 2026-12-23, con el operario de prueba
- **Síntoma:** un operario que escribe `/manage` o `/manageAdministration` en la dirección ve las dos pantallas. `/trend` y `/cpk` también abren.
- **Causa:** el permiso solo decide qué muestra el menú. Las páginas no lo comprueban.
- **Alcance:** puede ver registros y PDF. **No puede firmar:** eso sí valida el rol.
- **Arreglo propuesto:** que la vista compruebe `session.custom.adminPermissions` y muestre un aviso. Si `/trend` y `/cpk` también se restringen depende de O-05.

## Cerrados que dejaron una lección

### El ciclo equivocado después de firmar (P1, Corregido)

- **Síntoma:** registros duplicados o guardados en el ciclo anterior.
- **Causa:** se buscaba el último ciclo por `Timestamp`, y la firma y el Idle tienen la misma hora exacta.
- **Lección:** siempre `ORDER BY RegisterCode DESC`.

### Símbolos raros en las preguntas (P2, Corregido 2026-11-13)

- **Síntoma:** `VerificaciÃ³n` en pantalla y en el PDF. Volvía a aparecer después de corregirlo.
- **Causa:** archivos UTF-8 abiertos como Windows-1252, y una restauración que leía los bytes como Latin-1.
- **Lección:** preguntas y `.sql` solo en ASCII. Ver DEC-008.

### El PDF falla con error 500 (P1, Corregido en local)

- **Síntoma:** `StackOverflowError` al generar algunos reportes.
- **Causa:** sin la fuente Calibri, el texto no cabe en una caja muy baja que pagina.
- **Lección:** la fuente es parte de la infraestructura. Ver [infrastructure/README.md](../infrastructure/README.md).

### Dos estaciones mezcladas en un PDF (P1, Corregido 2026-10-28)

- **Síntoma:** el PDF de una estación traía registros de otra con el mismo número de ciclo.
- **Causa:** los reportes filtraban por nodo y no por estación.
- **Lección:** la llave del ciclo es estación-nodo + PAPO + `RegisterCode`.

## Plantilla

```
### BUG-NNN — {síntoma en una línea} (P0–P3, Abierto | Con spec | Corregido AAAA-MM-DD)

- **Encontrado:** {fecha, por quién o en qué}
- **Síntoma:** {lo que se ve}
- **Causa:** {confirmada, o "probable"}
- **Arreglo:** {qué se hizo, spec y rama}
- **Lección:** {la trampa que hay que recordar}
```
