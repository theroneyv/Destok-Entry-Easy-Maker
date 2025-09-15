/*
 * Desktop Entry Easy Maker (DEEM)
 * @autor: Roneiser Vargas <roneiserv2.0@gmail.com>
 */

#include <iostream>
#include <fstream>
#include <string>

using namespace std;

void show_version() {
	cout << "Desktop Entry Easy Maker (DEEM) v0.5" << endl;
}

void show_help() {
	cout << "Argumentos" << endl;
	cout << "  name              Nombre para la entrada de escritorio." << endl;
	cout << "  icon              Icono para la entrada de escritorio" << endl;
	cout << "  exec              Ruta de ejecutable o comando a ejecutar." << endl;
	cout << "  comment           Comentario para la entrada de escritorio (opcional)." << endl;
	cout << "  generic           Nombre generico para la entrada de escritorio (opcional)." << endl;
	cout << "  categories        Categorias para la entrada de escritorio (opcional)." << endl;
	cout << "Opciones" << endl;
	cout << "  -v o --version    Muestra la version de este programa." << endl;
	cout << "  -h o --help       Muestra el texto de ayuda (este texto)." << endl;
}

void show_usage() {
	cout << "Uso: deem \"name\" \"icon\" \"exec\" [argumentos opcionales: \"comment\", \"generic\", \"categories\"]" << endl;
	cout << "  o: deem [opcion: -h o --help, v o --version]" << endl;
}

void create_desktop_entry(string name, string icon, string exec, string comment, string categories, string generic_name) {
	string file_name = name + ".dektop";
	ofstream file(file_name);
	if (file.is_open()) {
		file << "[Desktop Entry]" << endl;
		file << "Type = Application" << endl;
		file << "Name = " << name << endl;
		file << "Icon = " << icon << endl;
		file << "Exec = " << exec << endl;
		if (comment != "") {
			file << "Comment = " << comment << endl;
		}
		if (categories != "") {
			file << "Categories = " << categories << endl;
		}
		if (generic_name != "") {
			file << "GenericName = " << generic_name << endl;
		}
	}
	file.close();
}

int main(int argc, char *argv[]) {
	show_version();
	if (argc > 1) {
		string option = argv[1];
		if (option == "-v" || option == "--version") {
			return 0;
		}
		else if (option == "-h" || option == "--help") {
			show_usage();
			show_help();
		}
		else {
			if (argc < 3) {
				cout << "Error: Faltan argumentos requeridos: \"icon\", \"exec\"" << endl;
			} else if (argc < 4) {
				cout << "Error: Falta un argumento requerido: \"exec\"" << endl;
			}
			else {
				if (argc == 7) {
					create_desktop_entry(argv[1], argv[2], argv[3], argv[4], argv[5], argv[6]);
				}
				else if (argc == 6) {
					create_desktop_entry(argv[1], argv[2], argv[3], argv[4], argv[5], "");
				}
				else if (argc == 5) {
					create_desktop_entry(argv[1], argv[2], argv[3], argv[4], "", "");
				}
				else {
					create_desktop_entry(argv[1], argv[2], argv[3], "", "", "");
				}
			}
		}
	} else {
		show_usage();
		cout << "Error: Ninguna opcion o argumento." << endl;
	}

	return 0;
}