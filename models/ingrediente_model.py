from database.db import get_connection

class IngredienteModel:
    def __init__(self):
        self.conn = get_connection()
        self.cursor = self.conn.cursor()

    def get_all(self):
        self.cursor.execute("""
            SELECT 
                id, 
                nombre, 
                cantidad, 
                costo_unitario,
                (cantidad * costo_unitario) AS costo_total
            FROM ingredientes
        """)
        return self.cursor.fetchall()

    def create(self, nombre, cantidad, costo_unitario):
        self.cursor.execute(
            "INSERT INTO ingredientes (nombre, cantidad, costo_unitario) VALUES (?, ?, ?)",
            (nombre, cantidad, costo_unitario)
        )
        self.conn.commit()

    def update(self, id_, nombre, cantidad, costo_unitario):
        self.cursor.execute(
            "UPDATE ingredientes SET nombre=?, cantidad=?, costo_unitario=? WHERE id=?",
            (nombre, cantidad, costo_unitario, id_)
        )
        self.conn.commit()

    def delete(self, id_):
        self.cursor.execute("DELETE FROM ingredientes WHERE id=?", (id_,))
        self.conn.commit()

    def get_by_id(self, id_):
        self.cursor.execute("SELECT * FROM ingredientes WHERE id=?", (id_,))
        return self.cursor.fetchone()
