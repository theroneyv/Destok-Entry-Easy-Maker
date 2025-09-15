#
# Desktop Entry Easy Maker (DEEM) 
# @autor: Roneiser Vargas <roneiserv2.0@gmail.com>
#

import sys
import os

def print_version():
	print('Desktop Entry Easy Make (DEEM) v0.5')

def print_usage():
	print('Uso: deem "name" "icon" "exec" [argumentos opcionales: "comment", "generic", "categories"]')
	print('  o: deem [opcion: -h o --help, -v o --version]')

def print_help():
	print('Argumentos')
	print('  name             Nombre para la entrada de escritorio.')
	print('  icon             Icono para la entrada de escritorio.')
	print('  exec             Ruta de ejecutable o comando a ejecutar.')
	print('  comment          Comentario para la entrada de escritorio (opcional)')
	print('  generic          Nombre generico para la entrada de escritorio (opcional)')
	print('  categories       Categorias para la entrada de escritorio (opcional)')
	print('Opciones')
	print('  -v o --version   Muestra la version de este programa.')
	print('  -h o --help      Muestra el texto de ayuda (este texto).')

def create_desktop_entry(name, icon, desktop_exec, comment="", generic="", categories=""):
	desktop_entry_content = [
	'[Desktop Entry]',
	'Type = Application',
	f'Name = {name}',
	f'Icon = {icon}',
	f'Exec = {desktop_exec}',
	]

	if comment:
		desktop_entry_content.append(f'Comment = {comment}')

	if generic:
		desktop_entry_content.append(f'GenericName = {generic}')

	if categories:
		desktop_entry_content.append(f'Categories = {categories}')

	desktop_entry = "\n".join(desktop_entry_content)

	file_name = f"{name}.desktop"
	file_path = os.path.join(os.getcwd(), file_name)
	with open(file_path, "w") as file:
		file.write(desktop_entry)

def main():
	print_version()
	if len(sys.argv) > 1:
		option = sys.argv[1]
		if option == "-h" or option == "--help":
			print_usage()
			print_help()
		elif option == "-v" or option == "--version":
			return
		else: 
			if len(sys.argv) < 3:
				print('Error: Faltan argumentos requeridos: "icon", "exec"')
			elif len(sys.argv) < 4:
				print('Error: Falta un argumento requerido: "exec"')
			else:
				create_desktop_entry(sys.argv[1], sys.argv[2], sys.argv[3], \
					sys.argv[4] if len(sys.argv) == 5 else "", \
					sys.argv[5] if len(sys.argv) == 6 else "", \
					sys.argv[6] if len(sys.argv) == 7 else "")
	else:
		print_usage();
		print('Error: Ninguna opcion o argumento.')


if __name__ == '__main__':
	main()