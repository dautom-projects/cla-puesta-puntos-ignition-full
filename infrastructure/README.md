# Infraestructura

**Mantiene:** el PM · **Última actualización:** 2026-12-23

Lo necesario para correr PAPO en un equipo de desarrollo. La infraestructura de producción es de Clarios y no se administra desde este repo.

## Ambientes

| Ambiente | Gateway | Base | Usuarios | Datos de planta |
|---|---|---|---|---|
| **Local** | Contenedor `PAPOS`, `http://localhost:8002` | `cla-db-papo`, en el contenedor `mssql` | Fuente `default`. No hay `ClariosAD` | No |
| **Producción** | Gateway de Clarios | `papo_db` | `ClariosAD` + `papo_db_users` | Sí |

No hay ambiente de pruebas intermedio: lo que depende del directorio o de tags se comprueba en producción después de desplegar.

## Qué hay aquí

| Archivo | Para qué |
|---|---|
| [`dev/docker-compose.yml`](dev/docker-compose.yml) | Gateway local, equivalente al que corre hoy en Portainer (stack `cla`) |
| [`dev/.env.example`](dev/.env.example) | Variables que necesita. Se copia a `.env`, que no se versiona |

> El gateway en uso lo administra Portainer. Este compose sirve para reconstruirlo o para montarlo en otro equipo; **no se corren los dos a la vez**: comparten nombre, puertos y carpeta de datos.

## Montarlo en un equipo nuevo

1. Clonar el repo en `<carpeta>/data/projects`, que es donde el gateway lee los proyectos.
2. Copiar `dev/.env.example` a `dev/.env` y completar los valores.
3. Restaurar en el gateway un respaldo (`.gwbk/`) para tener conexiones, tags y fuentes de usuario. Un gateway vacío abre, pero sin datos.
4. Tener un SQL Server con una copia de pruebas de `papo_db` y apuntar ahí la conexión `papo_db` del gateway.
5. Agregar a `data/ignition.conf`, con el siguiente número libre:

   ```
   wrapper.java.additional.N=-Dignition.projects.scanFrequency=10
   ```

   Sin esta línea, un cambio en disco tarda hasta 5 minutos en verse.
6. Levantar el gateway y abrir `http://localhost:8002/data/perspective/client/cla-project`.

```bash
docker compose --env-file infrastructure/dev/.env -f infrastructure/dev/docker-compose.yml up -d
```

## Cuidados

- **La licencia de prueba** se detiene cada 2 horas. Se reinicia desde la página del gateway.
- **La fuente Calibri** no viene en la imagen. Sin ella los PDF se desbordan o fallan con error 500. El compose monta la carpeta de fuentes; en Portainer se copia a mano y se pierde al recrear el contenedor.
- **El gateway lee la carpeta del repo.** Cambiar de rama cambia la aplicación que está corriendo en unos 10 segundos.
- **El tema del gateway** está fuera del proyecto: se copia desde `gateway-themes/` y hay que reiniciar Perspective.

## Secretos

Ninguna clave va en el repo ni en estos documentos. `.env` está ignorado por Git; las credenciales de la base y de los usuarios de prueba viven en `~/.config/papo-sql/`, fuera del repo.
