import sqlite3
import os

DB_FILE = "data/dulce_magia.db"

def init_db():
    if os.path.exists(DB_FILE):
        print("Base de datos ya existe.")
        return

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Tabla ventas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            cantidad INTEGER,
            total REAL,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')

    # Tabla ingredientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ingredientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL DEFAULT 0,
            costo_unitario REAL NOT NULL DEFAULT 0.0
        );
    ''')

    # Tabla postres
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS postres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL DEFAULT 0,
            precio REAL NOT NULL DEFAULT 0
        );
    ''')

    # Relación Postre ↔ Ingredientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS postre_ingredientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            postre_id INTEGER NOT NULL,
            ingrediente_id INTEGER NOT NULL,
            cantidad_usada REAL NOT NULL DEFAULT 0,
            FOREIGN KEY (postre_id) REFERENCES postres(id) ON DELETE CASCADE,
            FOREIGN KEY (ingrediente_id) REFERENCES ingredientes(id) ON DELETE CASCADE
        );
    ''')

    # Seeders ingredientes
    ingredientes = [
        ("Manzana", 50, 0.5),
        ("Harina", 20, 1.0),
        ("Azúcar", 30, 0.8),
        ("Mantequilla", 10, 2.0),
        ("Huevos", 40, 0.3)
    ]
    cursor.executemany("INSERT INTO ingredientes (nombre, cantidad, costo_unitario) VALUES (?, ?, ?)", ingredientes)

    # Seeders postres
    cursor.execute("INSERT INTO postres (nombre, cantidad) VALUES (?, ?)", ("Pie de Manzana", 5))
    postre_id = cursor.lastrowid

    # Relación postre ↔ ingredientes (ejemplo Pie de Manzana)
    relacion = [
        (postre_id, 1, 3),  # 3 manzanas
        (postre_id, 2, 2),  # 2 harina
        (postre_id, 3, 1)   # 1 azúcar
    ]
    cursor.executemany("INSERT INTO postre_ingrediente (postre_id, ingrediente_id, cantidad) VALUES (?, ?, ?)", relacion)

    conn.commit()
    conn.close()
    print("Base de datos creada y seeders insertados.")

if __name__ == "__main__":
    init_db()
