# Desktop Entry Easy Maker (DEEM)

Crea *entradas de escritorio* de manera instantanea por medio de linea de comandos.

## Instalar

Para una instalacion rapida usa el script **install.sh** con permisos de super usuario (sudo) desde el mismo directorio.

`sudo ./install.sh`

## Uso

`deem 'name' 'exec' 'icon' [argumentos opcionales: 'comment', 'generic', 'categories']`

* `name`          Nombre para la entrada de escritorio.
* `exec`          Ruta de programa o comando a ejectuar para la entrada de escritorio.
* `icon`          Icono para la entrada de escritorio.
* `comment`       Comentario para la entrada de escritorio (Opcional).
* `generic`       Nombre generico para la entrada de escritorio (Opcional).
* `categories`    Categorias para la entrada de escritorio (Opcional).

`deem [opciones]`

**Opciones**
* `-h o --help`  Mostrar este text.
* `-v o --version`  Mostrar informacion de la version del programa.
