import sqlite3
from google.genai import types

DB_NAME = "travel_memory.db"

def init_db():
    """Cria a tabela se não existir"""
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   role TEXT NOT NULL,
                   content TEXT NOT NULL,
                   timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                   )
''')
    connection.commit()
    connection.close

def save_message(role: str, text: str):
    """Salva uma mensagem (user ou model) no banco."""
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute('INSERT INTO history (role, content) VALUES (?, ?)', (role, text))
    connection.commit()
    connection.close()

    print("Mensagem salva com sucessso.")

def load_history():
    """Recupera o histórico formatado pelo Google GenAI."""
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute('SELECT role, content FROM history ORDER BY id ASC')
    rows = cursor.fetchall()
    connection.close()

    history = []
    for role, content in rows:
        history.append(types.Content(
            role=role,
            parts=[types.Part(text=content)]
        ))

    print("Histórico carregado com sucessso.")
    return history

def clear_memory():
    """Apaga toda a memória salva"""
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute('DELETE FROM history')
    connection.commit()
    connection.close()
    print("Memória apagada com sucessso.")
