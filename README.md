# Library (Odoo 17)

Módulo sencillo para gestionar libros con estados y préstamos.

## Características
- Modelo `library.book` con título, autor y fecha de publicación.
- Botón heredado para marcar un libro como prestado.
- Campos y acciones para gestionar el estado: `available`, `borrowed`, `reserved`.
- Registro de quién y cuándo se prestó el libro, teniendo en cuenta la librería (compañía).
- Historial de cambios usando el chatter por defecto de Odoo (mail.thread) al final del formulario.
- Botones y barra de estado visibles en la cabecera.
- Seguridad: usuarios internos (`base.group_user`) acceden al módulo; el botón "Mark as Borrowed" se restringe al grupo "Librarians".
- Icono de la aplicación: `static/description/icon.png`.

## Estructura
- Modelos: herencia sobre `library.book` para añadir acciones y campos (`state`, préstamo).
- Vistas: herencias del formulario base para botones y agrupación de campos.
- Seguridad: ACLs para usuarios internos y grupo `Librarians` solo para acciones específicas.
- Traducciones: `i18n/es.po` y `i18n/es_ES.po` para español.

## Instalación
1. Copiar el módulo en `server/addons/library`.
2. Actualizar la lista de aplicaciones.
3. Instalar el módulo "Library".
4. (Opcional) Asignar a ciertos usuarios el grupo "Librarians" para usar el botón "Mark as Borrowed".
5. (Opcional) Ajustar menús/botones adicionales si deseas restringir más acciones.

## Uso
- Crear libros desde el menú Library > Books.
- Usar la barra de estado y botones para reservar, prestar o devolver.
- Revisar el historial de cambios en el chatter al final del formulario.

## Traducciones
- Idiomas soportados: Español genérico (`es`) y Español (España) (`es_ES`).
- Para aplicar: Ajustes > Traducciones > Idiomas > seleccionar `Spanish / Español (es_ES)` > “Actualizar términos”.
- Alternativamente: actualizar el módulo desde Apps para recargar los `.po`.

## Notas técnicas (Odoo 17)
- Vistas usan modificadores con expresiones (`invisible="..."`) en lugar de `attrs`/`states`.
- El historial se gestiona con `mail.thread` (no se crea un modelo de log propio).
- Dependencias: `base`, `mail`.
