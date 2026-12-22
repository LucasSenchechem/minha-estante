import sqlite3

CAMINHO_BANCO = "estante.db"


def conectar():
    """Abre a conexão com o banco."""
    conexao = sqlite3.connect(CAMINHO_BANCO)
    return conexao


def criar_tabelas():
    """Cria as tabelas, se ainda NÃO existir"""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            paginas INTEGER NOT NULL CHECK (paginas > 0),
            ano_publicacao INTEGER,
            data_inicio TEXT,
            data_fim TEXT,
            avaliacao INTEGER CHECK (avaliacao BETWEEN 1 AND 5)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metas (
            ano INTEGER PRIMARY KEY,
            quantidade INTEGER NOT NULL CHECK (quantidade > 0)
        )
    """)
    conexao.commit()
    conexao.close()
