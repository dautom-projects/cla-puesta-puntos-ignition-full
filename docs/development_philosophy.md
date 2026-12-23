# Filosofía de desarrollo

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Cómo decidimos cuando una regla no alcanza. Las reglas de sintaxis están en [`.claude/rules/`](../.claude/rules/); aquí van los principios.

## Principios

1. **La planta no se detiene por nosotros.** Un cambio que puede dejar a un operario sin formulario se prueba con un registro real en el gateway local antes de empaquetarlo.
2. **Lo guardado es sagrado.** Una respuesta que se ve en pantalla tiene que ser la misma en la base y en el PDF. Ningún cambio de diseño, texto o estructura puede alterar qué se guarda.
3. **La lógica vive una sola vez.** Va en `papo_core`. Si una vista necesita lo que otra ya hace, se comparte; no se copia.
4. **La vista solo distribuye.** Bindings, contenedores y llamadas de una línea. Ni consultas, ni colores, ni reglas de negocio.
5. **Mismo problema, mismo objeto.** Un campo nuevo usa `Objects/`. Un campo nativo necesita una razón escrita.
6. **Cambios pequeños y reversibles.** Un commit por formulario o por familia, para poder devolver uno sin tocar los demás.
7. **Una máquina no firma por una persona.** Lo que hace el sistema queda marcado como `SYSTEM` y se nota en los reportes.
8. **Preguntar antes que suponer.** Un formulario raro casi siempre tiene una razón de la planta. Se reporta; no se corrige de paso.
9. **Evidencia, no opinión.** "Funciona" significa que alguien lo vio: la pantalla, la fila en la base, el PDF.

## Código

| Tema | Regla |
|---|---|
| Lenguaje | Jython 2.7. Nada exclusivo de Python 3 |
| Estilo | Tabs, `camelCase`, helpers privados con `_` |
| Docstring | Version, Changelog, Args, Returns |
| Comentarios | En inglés; dicen qué hace el código |
| Errores | Un solo `try/except` por función pública |
| None | `is` / `is not` |
| Turnos | `papo_core.ui.getShift()`. Nunca `getHour24()`: depende de la zona del servidor |
| Base de datos | Parámetros con `?`; conexión desde `custom.dbConnection` |
| Vistas | `view.json` se edita por partes. Nunca se reescribe con `json.dump`: Ignition escapa caracteres que Python pierde |

## Idioma

| Qué | Idioma |
|---|---|
| Documentos, commits de resumen, PR, bitácoras | Español |
| Código, nombres, comentarios, tipos de commit (`fix:`, `feat:`) | Inglés |
| Textos que ve el usuario | Español |
| Preguntas en la base y archivos `.sql` | Español sin tildes ni ñ |

## Logging

- Un logger por módulo o con la referencia del PAPO como nombre: así se filtra por formulario.
- `error` para lo que impidió guardar o firmar; `info` para los procesos automáticos (cuántos cerró, cuántos revisó).
- Nunca se escriben contraseñas ni el contenido completo de un registro.
- Un error no se calla: si el usuario perdió algo, ve un aviso.

## Seguridad

- Ninguna clave en el repo, en un documento ni en un chat. Se dice dónde está, no cuánto vale.
- La interfaz esconde, pero **quien valida es el script**: toda acción sensible comprueba rol y estación en `papo_core`.
- Agentes: solo lectura en bases de datos, salvo guardar formularios de prueba en la base local. Producción, nunca.
- Ni nombres, ni Global ID, ni IP reales en documentos o capturas.

## Pruebas

| Nivel | Qué es | Cuándo |
|---|---|---|
| **Estático** | papo-lint y papo-qa | Siempre que cambie una vista |
| **En pantalla** | Abrir, llenar, guardar y firmar a 1920x1080 en el gateway local | Siempre que cambie algo visible |
| **De datos** | Comparar el registro guardado con lo que se escribió | Si cambian campos, guardado o firmas |
| **De PDF** | Generar el PDF de un ciclo de prueba | Si cambian ítems o reportes |
| **Tablet** | Lo mismo a 1280x800 | Si cambia la distribución |
| **En producción** | Lo que depende de `ClariosAD`, tags o IP | Después de desplegar, lo hace el líder |

Lo que no se pudo probar se dice. No se da por bueno.

## Terminado significa

- [ ] Cumple los criterios de aceptación de su spec, uno por uno
- [ ] Pasan las compuertas locales de [devops_pipeline.md](devops_pipeline.md)
- [ ] Se vio funcionando en el gateway local, o dice qué no se pudo probar
- [ ] Tiene su fila en `DEPLOY_INVENTORY.md`
- [ ] Están al día los documentos que la tabla de [contract-sync.md](contract-sync.md) pide
- [ ] El líder lo probó
