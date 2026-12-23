# Acerca de PAPO

**Mantiene:** el PM · **Última actualización:** 2026-12-23

## En una frase

PAPO reemplaza los formatos en papel de puesta a punto por formularios digitales que se llenan en la estación, se firman dos veces y quedan listos como PDF para auditoría.

## El problema

Cada máquina de la planta tiene un formato de control (seguridad, estado de la máquina, parámetros de proceso) que se llena al inicio del turno y varias veces durante él. En papel no hay forma de saber en el momento qué falta, quién firmó, ni de analizar los valores.

## Quién lo usa

| Actor | Qué hace en PAPO |
|---|---|
| **Operario** | Abre los formularios de su estación, guarda los registros del turno y firma al terminar |
| **Supervisor** | Revisa lo registrado y firma, en la estación o desde Gestión |
| **Gerencia / coordinación** | Mira qué se hizo y qué quedó sin firma por área y supervisor |
| **Calidad / procesos** | Consulta PDF, tendencias y capacidad del proceso (Cpk, Ppk) |
| **Administrador / integrador** | Configura nodos y estaciones; firma sin restricción de estación |

## Dónde se usa

Clarios, sitios Andina (Ensamble, F&A, Metalurgia, OREC) y Pacífico (General: cajas, cubiertas y sobrecubiertas). Un PC fijo por estación, a 1920x1080, y tablets de 10" a 1280x800.

## En números

Base de pruebas y repo al 2026-12-23:

| Qué | Cuánto |
|---|:-:|
| Referencias de formulario (PAPO) | 74, de las cuales 18 son clones de otra |
| Vistas de formulario | 231, sin contar copias entre carpetas ni pilotos |
| Preguntas | 3.213 |
| Plantillas de PDF | 66 por referencia |
| Estaciones | 48 |

El detalle por referencia está en [form_catalog.md](form_catalog.md).

## Vocabulario

| Término | Significado |
|---|---|
| **PAPO** | Puesta a punto: un formulario con su referencia (por ejemplo `EA11-1101`). También el nombre de la aplicación |
| **Registro** | Un guardado de un formulario: Inicio, 1 hora, cambio de referencia, Fin… |
| **Ciclo** | Todos los registros de un PAPO en una estación, desde el Inicio hasta la firma del operario. En la base es el `RegisterCode` |
| **Nodo** | Un punto de la planta: empresa, sitio, área, línea o celda |
| **Estación** | El PC del piso. Se reconoce por su IP |
| **Clon** | PAPO que usa las preguntas y el PDF de otro (por ejemplo, las 12 rejilladoras) |
| **Cierre automático** | El sistema firma por el operario lo que quedó abierto al cambiar el turno |
| **Revisión automática** | El sistema marca "Revisado" lo que el supervisor no firmó en 3 horas |
