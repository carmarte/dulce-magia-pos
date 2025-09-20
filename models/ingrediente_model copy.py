from database.db import get_connection

def crear_ingrediente(nombre, descripcion, costo, cantidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO ingredientes (nombre, descripcion, costo, cantidad) VALUES (?, ?, ?, ?)",
                   (nombre, descripcion, costo, cantidad))
    conn.commit()
    conn.close()

def listar_ingredientes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ingredientes")
    rows = cursor.fetchall()
    conn.close()
    return rows

def editar_ingrediente(id_, nombre, descripcion, costo, cantidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE ingredientes SET nombre=?, descripcion=?, costo=?, cantidad=? WHERE id=?",
                   (nombre, descripcion, costo, cantidad, id_))
    conn.commit()
    conn.close()

def eliminar_ingrediente(id_):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM ingredientes WHERE id=?", (id_,))
    conn.commit()
    conn.close()
