#! /bin/python3

import sys
import os 

def create_desktop_entry(NAME, EXEC, ICON, COMMENT=None, GENERIC_NAME=None, CATEGORIES=None):
	file_name = f"{NAME}.desktop"
	file_path = os.path.join(os.getcwd(), file_name)

	desktop_entry_content = [
	"[Desktop Entry]", 
	"Type=Application", 
	f"Name={NAME}",
	f"Exec={EXEC}",
	f"Icon={ICON}"
	]

	if COMMENT != None:
		desktop_entry_content.append(f"Comment={COMMENT}")

	if GENERIC_NAME != None:
		desktop_entry_content.append(f"GenericName={GENERIC_NAME}")

	if CATEGORIES != None:
		desktop_entry_content.append(f"Categories={CATEGORIES}")

	desktop_entry = "\n".join(desktop_entry_content)

	try:
		with open(file_path, "w") as file:
			file.write(desktop_entry)
			print(f'Archivo creado correctamente en: "{file_path}"')
	except IOError as e:
		print(f"Error al crear el archivo: {e}")

def print_version():
	print("Desktop Entry Easy Maker (DEEM) v0.2")

def print_usage():
	print("""
Uso: deem 'name' 'exec' 'icon' [argumentos opcionales: 'comment', 'generic', 'categories'] (ej. deem 'xeyes' 'xeyes' 'xeyes')
  o: deem [opcion] (ej. deem -h)
		""".strip())

def print_help():
	print_usage()
	print("""
Argumentos posicionales:
  name                Nombre para la entrada de escritorio.
  exec                Ruta de programa o comando a ejectuar para la entrada de escritorio.
  icon                Icono para la entrada de.
  comment             (Opcional) Comentario para la entrada de escritorio.
  generic             (Opcional) Nombre generico para la entrada de escritorio.
  categories          (Opcional) Categoria(s) para la entrada de escritorio. Si son varios, entre comillas '', y separados por punto y coma ';'.
Opciones:
  -h o --help         Mostrar este texto.
  -v o --version      Mostrar informacion de la version del programa.
		""".strip())

def main():
	if not len(sys.argv) > 1:
		print_version()
		print("Error: Ninguna opcion de argumento")
		print_usage()
		return

	if sys.argv[1] == "-h" or sys.argv[1] == "--help":
		print_version()
		print_help()
	elif sys.argv[1] == "-v" or sys.argv[1] == "--version":
		print_version()
	else:
		print_version()
		if not len(sys.argv) > 2:
			print("Error: Faltan argumentos requeridos: exec, icon")
			print_usage()
			return
		elif not len(sys.argv) > 3:
			print("Error: Falta un argumento requerido: icon")
			print_usage()
			return
		else:
			create_desktop_entry(NAME=sys.argv[1], EXEC=sys.argv[2], ICON=sys.argv[3], COMMENT=sys.argv[4] if len(sys.argv) > 4 else None, GENERIC_NAME=sys.argv[5] if len(sys.argv) > 5 else None, CATEGORIES=sys.argv[6] if len(sys.argv) > 6 else None)


if __name__ == '__main__':
	main()
