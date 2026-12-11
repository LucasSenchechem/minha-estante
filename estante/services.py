from datetime import date

from estante.repository import (
    buscar_livro_por_id,
    buscar_livros,
    excluir_livro,
    inserir_livros,
    listar_livros,
)


def cadastrar_livros(titulo, autor, paginas, ano_publicacao=None):
    """Valida os dados e cadastra o livro. Depois, devolve o ID gerado."""
    titulo, autor, paginas, ano_publicacao = validar_dados_livro(titulo, autor, paginas, ano_publicacao)
    return inserir_livros(titulo, autor, paginas, ano_publicacao)

def obter_livros():
    """Devolve todos os livros."""
    return listar_livros()


def remover_livro(livro_id):
    """Remove o livro pelo id. Dá erro se o id for inválido ou não existir"""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")

    apagados = excluir_livro(livro_id)
    if apagados == 0:
        raise ValueError("Nenhum livro encontrado com esse id.")


def obter_detalhes_do_livro(livro_id):
    """Obtem detalhes do livro pelo id. Dá erro se o id for inválido ou não existir"""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")
        
    detalhes = buscar_livro_por_id(livro_id)
    if detalhes is None:
        raise ValueError("Nenhum livro encontrado com esse id.")

    return detalhes


def buscar_livros_por_termo(termo):
    termo = termo.strip()
    if not termo:
        raise ValueError("Nenhum termo digitado.")
    
    return buscar_livros(termo)


def editar_dados_do_livro(titulo, autor, paginas, ano_publicacao=None):
    pass


def validar_dados_livro(titulo, autor, paginas, ano_publicacao):
    
    # 1. Tirar espaços extras das pontas
        titulo = titulo.strip()
        autor = autor.strip()
    
        # 2. Título e autor são obrigatórios
    
        if not titulo:
            raise ValueError("O título é obrigatório.")
    
        if not autor:
            raise ValueError("O autor do livro é obrigatório.")
    
        # 3. Páginas: converter para número e validar
        try:
            paginas = int(paginas)
        except ValueError:
            raise ValueError("O número de páginas deve ser um número inteiro.")
    
        if paginas <= 0:
            raise ValueError("O número de páginas deve ser maior que zero.")
        # 4. Ano: opcional, mas não pode ser no futuro (RN01)
        if ano_publicacao:
            try:
                ano_publicacao = int(ano_publicacao)
            except ValueError:
                raise ValueError("O ano de publicação deve ser um número inteiro.")
    
            if ano_publicacao > date.today().year:
                raise ValueError("O ano de publicação não pode ser no futuro.")
        else:
            ano_publicacao = None

        return titulo, autor, paginas, ano_publicacao






