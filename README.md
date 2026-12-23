# PAPO — Puestas a punto digitales

Aplicación de formularios de piso ("puestas a punto") de la planta Clarios, en Ignition Perspective 8.1.19 y SQL Server. Los operarios registran los controles de cada turno en su estación, el operario y el supervisor firman, y el sistema genera el PDF del formato oficial.

## Por dónde empezar

| Si vas a… | Lee |
|---|---|
| Entender qué es PAPO y para quién | [docs/about.md](docs/about.md) |
| Trabajar en el repo (persona o agente) | [docs/claude_project_instructions.md](docs/claude_project_instructions.md) y [CLAUDE.md](CLAUDE.md) |
| Saber en qué va el proyecto | [docs/agent_handoff.md](docs/agent_handoff.md) |
| Levantar el entorno local | [infrastructure/README.md](infrastructure/README.md) |
| Desplegar a producción | [docs/devops_pipeline.md](docs/devops_pipeline.md) |

## Qué hay en el repo

| Carpeta | Contenido |
|---|---|
| `cla-project/` | El proyecto Ignition: vistas, estilos, reportes, Project Library y eventos |
| `gateway-themes/` | Copia versionada del tema del gateway (se despliega aparte) |
| `docs/` | Contexto del proyecto: alcance, comportamiento, arquitectura, proceso y registros |
| `infrastructure/` | Entorno local con Docker |
| `.claude/` | Reglas, skills y documentación técnica de detalle |
| `.gwbk/`, `.project/`, `.tags/`, `.dbbk/` | Respaldos y exportaciones de producción |

## Mapa de `docs/`

**Qué se construye:** [requisitos](docs/papo_requirements.md) · [functional spec](docs/functional_spec.md) · [historias de usuario](docs/user_stories/README.md) · [wireframes](docs/wireframes/README.md) · [catálogo de formularios](docs/form_catalog.md)

**Cómo está hecho:** [arquitectura](docs/architecture.md) · [base de datos](docs/db_schema.md) · [contratos que se mueven juntos](docs/contract-sync.md)

**Cómo se trabaja:** [filosofía](docs/development_philosophy.md) · [workflow](docs/development_workflow.md) · [pipeline](docs/devops_pipeline.md)

**En qué va:** [metas](docs/goals.md) · [gestión y tareas](docs/project_management.md) · [backlog](docs/backlog.md) · [bugs](docs/bug_log.md) · [decisiones](docs/decision-log.md) · [entregado](docs/completed_development.md) · [CHANGELOG](CHANGELOG.md)
