import sqlite3
import os

# Usar o diretório do arquivo databaseHandler.py para o banco de dados
DB_NAME = os.path.join(os.path.dirname(__file__), 'scores.db')

def init_db():
    """Inicializa o banco de dados e cria a tabela scores se não existir."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            score INTEGER NOT NULL,
            data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def inserir_score(nome, score):
    """Insere um novo score no banco de dados."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO scores (nome, score) VALUES (?, ?)', (nome, score))
    conn.commit()
    conn.close()

def listar_scores():
    """Retorna uma lista de tuplas (nome, score) ordenados por score decrescente."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT nome, score FROM scores ORDER BY score DESC')
    dados = cursor.fetchall()
    conn.close()
    return dados

# Inicializar o banco na primeira execução
if not os.path.exists(DB_NAME):
    init_db()