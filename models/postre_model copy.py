from database.db import get_connection

def crear_postre(nombre, descripcion, precio, cantidad, ingredientes):
    """
    Crea un nuevo postre, asocia sus ingredientes y descuenta del stock.

    Args:
        nombre (str): Nombre del postre.
        descripcion (str): Descripción del postre.
        precio (float): Precio de venta del postre.
        cantidad (int): Cantidad de postres a crear.
        ingredientes (list): Lista de tuplas (ingrediente_id, cantidad_por_unidad).
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO postres (nombre, descripcion, precio, cantidad)
        VALUES (?, ?, ?, ?)
    """, (nombre, descripcion, precio, cantidad))
    postre_id = cursor.lastrowid

    for ing_id, cant_por_unidad in ingredientes:
        cursor.execute("""
            INSERT INTO postre_ingrediente (postre_id, ingrediente_id, cantidad)
            VALUES (?, ?, ?)
        """, (postre_id, ing_id, cant_por_unidad))

        # Descontar ingredientes proporcionales a la cantidad de postres creados
        cantidad_total = cant_por_unidad * cantidad
        cursor.execute("""
            UPDATE ingredientes
            SET cantidad = cantidad - ?
            WHERE id=?
        """, (cantidad_total, ing_id))

    conn.commit()
    conn.close()

def listar_postres():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM postres")
    rows = cursor.fetchall()
    conn.close()
    return rows

def editar_postre(id_, nombre, descripcion, precio):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE postres SET nombre=?, descripcion=?, precio=? WHERE id=?",
                   (nombre, descripcion, precio, id_))
    conn.commit()
    conn.close()

def eliminar_postre(id_):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM postres WHERE id=?", (id_,))
    conn.commit()
    conn.close()

# Relación Postre ↔ Ingredientes
def agregar_ingrediente_a_postre(postre_id, ingrediente_id, cantidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO postre_ingrediente (postre_id, ingrediente_id, cantidad) VALUES (?, ?, ?)",
                   (postre_id, ingrediente_id, cantidad))
    conn.commit()
    conn.close()

def listar_ingredientes_de_postre(postre_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT i.nombre, pi.cantidad 
    FROM postre_ingrediente pi
    JOIN ingredientes i ON pi.ingrediente_id = i.id
    WHERE pi.postre_id=?
    """, (postre_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def listar_postres_con_ingredientes():
    """
    Devuelve todos los postres y sus ingredientes como lista de tuplas:
    (id, nombre, descripcion, precio, cantidad, 'Ingrediente1 xCant, Ingrediente2 xCant')
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nombre, descripcion, precio, cantidad FROM postres")
    postres = cursor.fetchall()
    data = []

    for p in postres:
        postre_id = p[0]
        cursor.execute("""
            SELECT i.nombre, pi.cantidad
            FROM postre_ingrediente pi
            JOIN ingredientes i ON pi.ingrediente_id = i.id
            WHERE pi.postre_id = ?
        """, (postre_id,))
        ingredientes = cursor.fetchall()
        ingredientes_str = ", ".join([f"{ing[0]} x{ing[1]}" for ing in ingredientes]) if ingredientes else "N/A"
        data.append(p + (ingredientes_str,))

    conn.close()
    return data

def obtener_postre_con_ingredientes(postre_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Traer info del postre
    cursor.execute("SELECT id, nombre, descripcion, precio, cantidad FROM postres WHERE id = ?", (postre_id,))
    postre = cursor.fetchone()

    # Traer ingredientes relacionados
    cursor.execute("""
        SELECT i.id, i.nombre, pi.cantidad
        FROM postre_ingrediente pi
        JOIN ingredientes i ON pi.ingrediente_id = i.id
        WHERE pi.postre_id = ?
    """, (postre_id,))
    ingredientes = cursor.fetchall()

    conn.close()
    return postre, ingredientes

def actualizar_postre(postre_id, nombre, descripcion, precio, cantidad, ingredientes):
    conn = get_connection()
    cursor = conn.cursor()

    # Obtener cantidad actual antes de actualizar
    cursor.execute("SELECT cantidad FROM postres WHERE id=?", (postre_id,))
    cantidad_actual = cursor.fetchone()[0]

    # Actualizar datos básicos
    cursor.execute("""
        UPDATE postres
        SET nombre=?, descripcion=?, precio=?, cantidad=?
        WHERE id=?
    """, (nombre, descripcion, precio, cantidad, postre_id))

    # Limpiar ingredientes anteriores
    cursor.execute("DELETE FROM postre_ingrediente WHERE postre_id=?", (postre_id,))

    # Ajustar stock según diferencia de cantidad
    diferencia = cantidad - cantidad_actual

    for ing_id, cant_por_unidad in ingredientes:
        # Guardar relación en tabla intermedia
        cursor.execute("""
            INSERT INTO postre_ingrediente (postre_id, ingrediente_id, cantidad)
            VALUES (?, ?, ?)
        """, (postre_id, ing_id, cant_por_unidad))

        if diferencia != 0:
            # Calcular ingredientes totales a descontar/recuperar
            cantidad_total = cant_por_unidad * diferencia

            # Restar (o sumar si diferencia < 0) al inventario de ingredientes
            cursor.execute("""
                UPDATE ingredientes
                SET cantidad = cantidad - ?
                WHERE id=?
            """, (cantidad_total, ing_id))

    conn.commit()
    conn.close()

def listar_postres_con_costo_total():
    """
    Devuelve una lista de todos los postres, incluyendo el costo total de sus ingredientes.

    Returns:
        list: Una lista de tuplas, donde cada tupla contiene:
              (id, nombre, descripcion, precio, cantidad, 'Ingrediente1 xCant, ...', costo_total)
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nombre, descripcion, precio, cantidad FROM postres")
    postres = cursor.fetchall()
    data = []

    for p in postres:
        postre_id = p[0]

        # Traer ingredientes
        cursor.execute("""
            SELECT i.nombre, pi.cantidad, i.costo
            FROM postre_ingrediente pi
            JOIN ingredientes i ON pi.ingrediente_id = i.id
            WHERE pi.postre_id = ?
        """, (postre_id,))
        ingredientes = cursor.fetchall()

        # Crear string para mostrar
        ingredientes_str = ", ".join([f"{ing[0]} x{ing[1]}" for ing in ingredientes]) if ingredientes else "N/A"

        # Calcular costo total
        costo_total = sum(ing[1] * ing[2] for ing in ingredientes) if ingredientes else 0

        data.append(p + (ingredientes_str, costo_total))

    conn.close()
    return data
