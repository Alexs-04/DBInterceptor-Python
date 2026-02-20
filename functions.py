# =========================
# Funciones de gestión
# =========================

def show_num_tables(conn, schema_owner=None):
    cursor = conn.cursor()
    if schema_owner:
        cursor.execute("""
            SELECT COUNT(*) 
            FROM all_tables 
            WHERE owner = :owner
        """, {"owner": schema_owner.upper()})
        ctx = f"del esquema {schema_owner}"
    else:
        cursor.execute("SELECT COUNT(*) FROM user_tables")
        ctx = "del esquema actual (USER)"
    count = cursor.fetchone()[0]
    print(f"Número de tablas {ctx}: {count}")


def show_columns(conn, table, schema_owner=None):
    cursor = conn.cursor()
    if schema_owner:
        cursor.execute("""
            SELECT column_name, data_type 
            FROM all_tab_columns 
            WHERE owner = :owner AND table_name = :tabla
        """, {"owner": schema_owner.upper(), "tabla": table.upper()})
    else:
        cursor.execute("""
            SELECT column_name, data_type 
            FROM user_tab_columns 
            WHERE table_name = :tabla
        """, {"tabla": table.upper()})

    columns = cursor.fetchall()
    if columns:
        owner_lbl = f" ({schema_owner})" if schema_owner else ""
        print(f"Columnas de la tabla {table}{owner_lbl}:")
        for col, dtype in columns:
            print(f" - {col}: {dtype}")
    else:
        print(f"La tabla {table} no existe o no tiene columnas en el contexto indicado.")


def compare_schemas(conn, schema1, schema2):
    def get_schema(conn, owner):
        cursor = conn.cursor()
        cursor.execute("""
            SELECT table_name, column_name, data_type
            FROM all_tab_columns
            WHERE owner = :owner
        """, {"owner": owner.upper()})
        schema = {}
        for table, col, dtype in cursor:
            schema.setdefault(table, {})[col] = dtype
        return schema

    esquema1 = get_schema(conn, schema1)
    esquema2 = get_schema(conn, schema2)

    tablas1, tablas2 = set(esquema1), set(esquema2)
    print(f"\nTablas solo en {schema1}: {sorted(tablas1 - tablas2)}")
    print(f"Tablas solo en {schema2}: {sorted(tablas2 - tablas1)}")

    for tabla in sorted(tablas1 & tablas2):
        cols1, cols2 = esquema1[tabla], esquema2[tabla]
        only1 = sorted(set(cols1) - set(cols2))
        only2 = sorted(set(cols2) - set(cols1))
        if only1 or only2:
            print(f"\nComparando tabla {tabla}:")
            if only1:
                print(f" - Columnas solo en {schema1}: {only1}")
            if only2:
                print(f" - Columnas solo en {schema2}: {only2}")
        # Tipos distintos en columnas comunes
        for col in sorted(set(cols1) & set(cols2)):
            if cols1[col] != cols2[col]:
                print(f"   Diferencia en columna {col}: {schema1}={cols1[col]} | {schema2}={cols2[col]}")
