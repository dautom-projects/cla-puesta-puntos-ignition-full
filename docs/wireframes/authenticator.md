# Autenticación de supervisor

**Rol:** Supervisor, en la sesión de un operario · **Dispositivo:** PC y tablet · **Vista:** `Page/PopUps/Authenticator` · **Ruta:** popup `supervisorAuthPopup` (350x220)
**Imagen:** [`img/authenticator.png`](img/authenticator.png) · **Estado:** 🏁 Construido y coincide · **Actualizado:** 2026-12-23

![Autenticación](img/authenticator.png)

## 1. Para qué es

Permite que un supervisor firme el formulario con su usuario sin cerrar la sesión del operario.

## 2. Estructura

```
root (columna)
├─ "Autenticación de supervisor"
├─ Usuario
├─ Contraseña + ver/ocultar
└─ Cancelar · Aceptar
```

## 3. Datos y acciones

| Elemento | Muestra o hace | De dónde sale / qué dispara |
|---|---|---|
| Aceptar | Valida usuario, rol y estación, y firma | `system.security.validateUser`; roles de `session.custom.userSource`; IP contra `workstation.IpAddress` |
| Cancelar | Cierra sin firmar | — |

La contraseña no se guarda ni se escribe en el log.

## 4. Estados

| Estado | Qué se ve |
|---|---|
| Campos vacíos | "Campos Requeridos" |
| Clave errada | "Usuario o contrasena incorrectos" |
| Sin rol de supervisor | "Acceso Denegado" |
| Otro equipo | "Estacion no valida" (no aplica a administrador ni integrador) |
| Firmado | "Firma Exitosa" con la referencia y quién firmó; el popup se cierra |

## 6. Preguntas abiertas

- En el gateway local no existe el directorio de Clarios: el recorrido completo solo se puede probar en producción.
