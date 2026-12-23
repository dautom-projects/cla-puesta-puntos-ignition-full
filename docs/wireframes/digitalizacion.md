# Digitalización Puesta a Punto

**Rol:** Operario, Supervisor · **Dispositivo:** PC 1920x1080 y tablet 1280x800 · **Vista:** `Page/Digitalizacion_Template` · **Ruta:** `/nodeID/:nodeID/papoID/:papoID/workstationID/:workstationID/workstationnodeID/:workstationnodeID/digitalization`
**Imagen:** [`img/digitalizacion.png`](img/digitalizacion.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Respuestas del ciclo](img/digitalizacion.png)
![Formulario abierto](img/digitalizacion-formulario.png)

## 1. Para qué es

Es donde se llena un formulario: muestra lo registrado en el ciclo, abre cada tipo de registro y permite firmar.

## 2. Estructura

```
root (columna)
├─ Title_Header 49 px: volver + "Digitalizacion Puesta a Punto <Referencia> - <Nombre>"
├─ Barra 40 px
│  ├─ FlexRepeater de Embedded_Buttom: un botón por tipo de registro
│  └─ Button_Apply_1 "Firma Operario" · Button_Apply_2 "Firma Supervisor"
└─ Contenido: una de las dos
   ├─ Table: respuestas del ciclo
   └─ EmbeddedView: Form_<Referencia>_<tipo>
```

Formulario (`Form_*`):

```
root (columna)
├─ Título "FORMULARIO DE INICIO"
├─ SectionN (botón) + FlexContainerGroupN (campos)      ← por cada grupo de preguntas
├─ FlexContainerSupervisor: lista de supervisores        ← solo en algunos
├─ Observaciones
└─ Guardar · Cancelar
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Botones de registro | Los tipos con preguntas para este PAPO | `papoitem_registertype`; el clic abre la vista del tipo |
| Tabla | Una fila por pregunta y una columna por registro del ciclo | `queryTable` en la vista, por estación; se refresca con `refreshPreviewTable` |
| Pregunta | Texto | `papoitem.Description` |
| Respuesta | Lo que se guarda | `custom.item` del campo: `papoItemID`, `answer`, `registerTypeID` |
| Guardar | Pide confirmación y guarda | `papo_core.ui.confirmSave` → mensaje `saveDataRoot` → `papo_core.register.save` |
| Cancelar | Cierra sin guardar | Mensaje `closeEmbeded` |
| Firma Operario | Confirma y cierra el ciclo | Mensaje `signOperator` |
| Firma Supervisor | Firma directo o abre [la autenticación](authenticator.md) | Según el rol de la sesión |

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Ciclo sin registros | La tabla con las preguntas y sin columnas de respuesta ([imagen](img/digitalizacion-vacio.png)) |
| Confirmación | Popup "Guardar registro" con "No" y "Si" ([imagen](img/popup-confirmar.png)) |
| Ya firmado por el supervisor | Aviso "El formulario ya esta firmado" |
| Vista del tipo inexistente | "View Not Found" de Ignition en el lugar del formulario |
| Tablet | Botones en una fila y secciones con scroll ([imagen](img/digitalizacion-tablet.png)) |

## 6. Preguntas abiertas

- El manual v8 muestra la tabla y el formulario lado a lado; hoy se alternan. Hay que corregirlo en el manual.
