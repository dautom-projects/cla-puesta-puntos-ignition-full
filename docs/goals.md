# Metas

**Mantiene:** el PM · **Última actualización:** 2026-12-23

## Norte

Un sistema digital único para las puestas a punto: captura manual y desde PLC, doble firma en planta, PDF por turno y datos para análisis, con trazabilidad completa para auditoría. *(Fuente: Charter del proyecto, 2025-09-03.)*

## Hito actual

**La aplicación está en producción y estable.** El trabajo ahora es mantenerla con un proceso repetible:

1. Dejar documentado el proyecto con el estándar de Dautom (DOC-001).
2. Atender lo que reporte la planta sobre lo entregado el 2026-12-02.
3. Esperar la decisión sobre el módulo de administración y editor de formularios (presupuestado, sin aprobar; ver [backlog](backlog.md)).

## Criterios de éxito

| Criterio | Cómo se comprueba |
|---|---|
| Ningún registro se pierde ni se duplica | Lo guardado en pantalla es igual a lo que queda en `registerhistory` y al PDF |
| Todo formulario tiene un responsable | Ningún ciclo queda abierto más de un turno, salvo Granja de ácidos y Metalurgia |
| Una firma automática nunca parece humana | Los reportes y Seguimiento General distinguen al rol `SYSTEM` |
| La planta trabaja sin entrenamiento nuevo | Un cambio de diseño no cambia el flujo ni los textos de botones |
| Cada entrega se puede revertir | El zip de la entrega trae su bitácora y su forma de volver atrás |

## No son metas

- Reemplazar el MES ni el control de producción. En el repo hay popups y tablas de otros proyectos (OEE, Cpk de F&A) que no son de PAPO.
- Editar los PDF desde la aplicación: las plantillas se hacen en el Designer.
- Trabajar sin conexión con el gateway.
