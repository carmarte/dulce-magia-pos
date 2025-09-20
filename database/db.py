import sqlite3
import os

DB_NAME = "data/dulce_magia.db"

def get_connection():
    os.makedirs("data", exist_ok=True)  # crea carpeta si no existe
    conn = sqlite3.connect(DB_NAME)
    return conn

def init_db():
    conn = get_connection()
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

    conn.commit()
    conn.close()
