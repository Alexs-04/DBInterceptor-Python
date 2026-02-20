import oracledb

def connection_to_db(user, password, host, port, sid):
    try:
        dsn = oracledb.makedsn(host, port, sid=sid)
        conn = oracledb.connect(user=user, password=password, dsn=dsn)
        print("Conexión exitosa a la base de datos (SID)")
        return conn
    except Exception as e:
        print("Error al conectar:", e)
        return None
