from database.db import get_connection

def crear_producto(nombre, precio, cantidad, codigo):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO productos (nombre, precio, cantidad, codigo)
    VALUES (?, ?, ?, ?)
    """, (nombre, precio, cantidad, codigo))

    conn.commit()
    conn.close()

def listar_productos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nombre, precio, cantidad, codigo FROM productos")
    rows = cursor.fetchall()

    conn.close()
    return rows
