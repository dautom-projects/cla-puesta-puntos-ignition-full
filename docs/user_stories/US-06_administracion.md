# US-06 — Administración y editor de formularios

**Funciones:** FR-012 · **Estado:** 💡 Propuesta, presupuestada y sin aprobar

## Contexto

Hoy, crear un formulario o cambiar una pregunta exige el Designer, SQL y una persona de Dautom. Esta propuesta da a Clarios dos vistas para hacerlo por su cuenta. Los PDF se siguen haciendo en el Designer.

## Historias

| Código | Como… | quiero… | para… | Prioridad |
|---|---|---|---|---|
| US-06.1 | administrador | crear, editar y enlazar nodos, PAPOs y estaciones en una sola vista | configurar una línea nueva sin SQL | Alta |
| US-06.2 | administrador | crear y editar un formulario y sus preguntas | responder a un cambio del formato sin esperar un despliegue | Alta |
| US-06.3 | administrador | saber qué clave usar en el PDF para cada pregunta | conectar el formulario con el módulo de reportes sin adivinar | Alta |

## Aceptación

- **US-06.1:** *Dado* un PAPO enlazado a un nodo y una estación, *cuando* el operario de esa estación entra, *entonces* ve su tarjeta.
- **US-06.2:** *Dado* un formulario creado en la interfaz, *entonces* se llena, se guarda y se firma igual que los actuales.
- **US-06.3:** *Dada* una pregunta, *entonces* la vista muestra la clave exacta que va en la plantilla.

## Alcance implícito

| Decisión | En este caso | Va en |
|---|---|---|
| Formularios actuales | Siguen como vistas `Form_*`. Migrarlos no está en el alcance | [backlog.md](../backlog.md) |
| Preguntas con respuestas guardadas | Por definir: editarlas cambia cómo se lee el historial | Diseño de la función |
