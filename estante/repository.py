from estante.database import conectar


def inserir_livros(titulo, autor, paginas, ano_publicacao=None):
    """Insere um livro e devolve o ID que foi gerado para ele"""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO livros (titulo, autor, paginas, ano_publicacao) VALUES (?, ?, ?, ?)",
        (titulo, autor, paginas, ano_publicacao),
    )

    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id


def listar_livros():
    """Devolve todos os livros cadastrados"""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, titulo, autor, paginas, ano_publicacao FROM livros ORDER BY titulo")


    livros = cursor.fetchall()
    conexao.close()
    return livros
