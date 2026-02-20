import sys

from functions import show_num_tables, show_columns, compare_schemas
from menu import show_menu
from connection import connection_to_db

if __name__ == "__main__":
    conn = None
    while True:
        show_menu()
        option = input("Selecciona una opción: ").strip()

        if option == "1":
            usuario = input("Usuario: ").strip()
            password = input("Contraseña: ").strip()
            host = input("Host: ").strip()
            puerto = input("Puerto: ").strip()
            sid = input("SID: ").strip()
            conn = connection_to_db(usuario, password, host, puerto, sid)

        elif option == "2":
            if conn:
                owner = input("OWNER (dejar vacío para USER actual): ").strip()
                show_num_tables(conn, owner if owner else None)
            else:
                print("Primero conecta a la base de datos (opción 1).")

        elif option == "3":
            if conn:
                tabla = input("Nombre de la tabla: ").strip()
                owner = input("OWNER (dejar vacío para USER actual): ").strip()
                show_columns(conn, tabla, owner if owner else None)
            else:
                print("Primero conecta a la base de datos (opción 1).")

        elif option == "4":
            if conn:
                schema1 = input("Nombre del esquema 1 (OWNER): ").strip()
                schema2 = input("Nombre del esquema 2 (OWNER): ").strip()
                if not schema1 or not schema2:
                    print("Debes indicar ambos OWNERS.")
                else:
                    compare_schemas(conn, schema1, schema2)
            else:
                print("Primero conecta a la base de datos (opción 1).")

        elif option == "5":
            print("Saliendo del programa...")
            sys.exit()

        else:
            print("Opción inválida, intenta de nuevo.")
