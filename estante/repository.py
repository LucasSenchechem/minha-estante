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


def excluir_livro(livro_id):
    """Apaga o livro com seu id. Devolve quantas linhas foram apagadas."""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM livros WHERE id = ?", (livro_id,))

    conexao.commit()
    apagados = cursor.rowcount
    conexao.close()
    return apagados


def buscar_livro_por_id(livro_id):
    """Busca detalhes do livro a partir do seu id. Devolve os detalhes do livro selecionado. Devolve None se o id não existir."""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, titulo, autor, paginas, ano_publicacao FROM livros WHERE id = ?", (livro_id,))
    
    detalhes = cursor.fetchone()
    conexao.close()
    return detalhes


def buscar_livros(termo):
    """Devolve os livros buscados"""
    conexao = conectar()
    cursor = conexao.cursor()
    
    padrao = f"%{termo}%"
    cursor.execute("SELECT id, titulo, autor, paginas, ano_publicacao FROM livros WHERE titulo LIKE ? OR autor LIKE ? ORDER BY titulo", (padrao, padrao))
    
    
    resultado = cursor.fetchall()
    conexao.close()
    return resultado


def atualizar_livro(livro_id, titulo, autor, paginas, ano_publicacao):
    """Atualiza o livro pelo id. Devolve quantas linhas foram alteradas."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE livros SET titulo = ?, autor = ?, paginas = ?, ano_publicacao = ? WHERE id = ?", (titulo, autor, paginas, ano_publicacao, livro_id))
        
    conexao.commit()
    alterados = cursor.rowcount
    conexao.close()
    return alterados


def buscar_livro_por_titulo(titulo):
    """Devolve o livro buscado pelo título (sem diferenciar maiúsculas), ou None."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, titulo, autor, paginas, ano_publicacao FROM livros WHERE LOWER(titulo) = LOWER(?)", (titulo,))

    livro = cursor.fetchone()
    conexao.close()
    return livro


def registrar_inicio_leitura(livro_id, data_inicio):
    """Grava a data de início da leitura do livro. Devolve quantas linhas foram alteradas."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE livros SET data_inicio = ? WHERE id = ?", (data_inicio, livro_id))
    conexao.commit()
    inicio = cursor.rowcount
    conexao.close()
    return inicio


def registrar_fim_leitura(livro_id, data_fim):
    """Grava a data de fim da leitura do livro. Devolve quantas linhas foram alteradas."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE livros SET data_fim = ? WHERE id = ?", (data_fim, livro_id))
    conexao.commit()
    fim = cursor.rowcount
    conexao.close()
    return fim


def buscar_datas_leitura(livro_id):
    """Devolve (data_inicio, data_fim) do livro, ou None se o id não existir."""
    conexao = conectar()    
    cursor = conexao.cursor()
    cursor.execute("SELECT data_inicio, data_fim FROM livros WHERE id = ?", (livro_id,))
    datas = cursor.fetchone()
    conexao.close()
    return datas


def registrar_avaliacao(livro_id, avaliacao):
    """Registra a nota do livro após o fim da leitura do livro. Devolve quantas linhas foram alteradas."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE livros SET avaliacao = ? WHERE id = ?", (avaliacao, livro_id))
    conexao.commit()
    nota = cursor.rowcount
    conexao.close()
    return nota


def buscar_avaliacao(livro_id):
    """Devolve (avaliacao,) do livro, ou None se o id não existir."""
    conexao = conectar()    
    cursor = conexao.cursor()
    cursor.execute("SELECT avaliacao FROM livros WHERE id = ?", (livro_id,))
    nota = cursor.fetchone()
    conexao.close()
    return nota


def buscar_estatisticas():
    """Devolve (total de livros, livros lidos, páginas lidas, média das notas)."""
    conexao = conectar()    
    cursor = conexao.cursor()
    cursor.execute("SELECT COUNT(*) FROM livros")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*), SUM(paginas), AVG(avaliacao) FROM livros WHERE data_fim IS NOT NULL")
    lidos, paginas, media = cursor.fetchone()
    conexao.close()
    return total, lidos, paginas, media


def salvar_meta(ano, quantidade):
    """Grava a meta de livros do ano."""
    conexao = conectar()    
    cursor = conexao.cursor()
    cursor.execute("INSERT OR REPLACE INTO metas (ano, quantidade) VALUES (?, ?)", (ano, quantidade))
    conexao.commit()
    conexao.close()


def buscar_meta(ano):
    """Devolve (quantidade,) da meta do ano, ou None se não houver meta."""
    conexao = conectar()    
    cursor = conexao.cursor()
    cursor.execute("SELECT quantidade FROM metas WHERE ano = ?", (ano,))
    quantidade = cursor.fetchone()
    conexao.close()
    return quantidade


def contar_lidos_no_ano(ano):
    """Conta quantos livros tiveram a leitura terminada no ano."""
    conexao = conectar()    
    cursor = conexao.cursor()
    padrao = f"{ano}-%"
    cursor.execute("SELECT COUNT(*) FROM livros WHERE data_fim LIKE ?", (padrao,))
    quantidade = cursor.fetchone()[0]
    conexao.close()
    return quantidade


def listar_livros_completos():
    """Devolve todos os livros com todas as colunas, para exportação."""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, titulo, autor, paginas, ano_publicacao, data_inicio, data_fim, avaliacao FROM livros ORDER BY id")
    livros = cursor.fetchall()
    conexao.close()
    return livros   
