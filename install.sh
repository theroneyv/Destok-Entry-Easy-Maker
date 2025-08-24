#! /bin/bash

if [ $EUID -ne 0 ]; then
	echo "Accion no realizada. Este script debe ser lanzado con permiso de super usuario (sudo)."
	exit 0
fi

rm /opt/deem -r && mkdir /opt/deem
cp ./* /opt/deem

echo -e '#!/bin/bash\n/bin/python3 /opt/deem/deem.py "$@"' > /usr/bin/deem
chmod +x /usr/bin/deem

echo "Accion realizada correctamente. Instalacion completada."