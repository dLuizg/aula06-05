import sqlite3

def get_connection():
    conn = sqlite3.connect("cinema_ingressos.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cinemas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            capacidade INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS filmes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            duracao INTEGER NOT NULL,
            genero TEXT NOT NULL,
            classificacao TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cinema_id INTEGER NOT NULL,
            filme_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            preco_ingresso REAL NOT NULL,
            FOREIGN KEY (cinema_id) REFERENCES cinemas(id),
            FOREIGN KEY (filme_id) REFERENCES filmes(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingressos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sessao_id INTEGER NOT NULL,
            tipo TEXT NOT NULL,
            valor_pago REAL NOT NULL,
            FOREIGN KEY (sessao_id) REFERENCES sessoes(id)
        )
    """)

    conn.commit()
    return conn
