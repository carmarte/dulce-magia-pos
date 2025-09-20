from database.db import get_connection

class PostreModel:
    def __init__(self, db_path="database.db"):
        self.conn = get_connection
        self.cursor = self.conn.cursor()

    def get_all(self):
        self.cursor.execute("""
            SELECT 
                p.id,
                p.nombre,
                p.descripcion,
                p.cantidad,
                p.precio,
                IFNULL(SUM(pi.cantidad_usada * i.costo_unitario), 0) AS costo_total
            FROM postres p
            LEFT JOIN postre_ingredientes pi ON p.id = pi.postre_id
            LEFT JOIN ingredientes i ON pi.ingrediente_id = i.id
            GROUP BY p.id
        """)
        return self.cursor.fetchall()

    def create(self, nombre, descripcion, cantidad, precio):
        self.cursor.execute(
            "INSERT INTO postres (nombre, descripcion, cantidad, precio) VALUES (?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def update(self, id_, nombre, descripcion, cantidad, precio):
        self.cursor.execute(
            "UPDATE postres SET nombre=?, descripcion=?, cantidad=?, precio=? WHERE id=?",
            (nombre, descripcion, cantidad, precio, id_)
        )
        self.conn.commit()

    def delete(self, id_):
        self.cursor.execute("DELETE FROM postres WHERE id=?", (id_,))
        self.conn.commit()

    def get_by_id(self, id_):
        self.cursor.execute("SELECT * FROM postres WHERE id=?", (id_,))
        return self.cursor.fetchone()
