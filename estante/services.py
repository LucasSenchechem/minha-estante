import csv
from datetime import date, datetime

import estante.repository


def cadastrar_livros(titulo, autor, paginas, ano_publicacao=None):
    """Valida os dados e cadastra o livro. Depois, devolve o ID gerado."""
    titulo, autor, paginas, ano_publicacao = validar_dados_livro(
        titulo, autor, paginas, ano_publicacao
    )
    existente = estante.repository.buscar_livro_por_titulo(titulo)
    if existente is not None:
        raise ValueError("Já existe um livro com esse título.")
    return estante.repository.inserir_livros(titulo, autor, paginas, ano_publicacao)


def obter_livros():
    """Devolve todos os livros."""
    return estante.repository.listar_livros()


def remover_livro(livro_id):
    """Remove o livro pelo id. Dá erro se o id for inválido ou não existir"""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")

    apagados = estante.repository.excluir_livro(livro_id)
    if apagados == 0:
        raise ValueError("Nenhum livro encontrado com esse id.")


def obter_detalhes_do_livro(livro_id):
    """Obtem detalhes do livro pelo id. Dá erro se o id for inválido ou não existir"""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")

    detalhes = estante.repository.buscar_livro_por_id(livro_id)
    if detalhes is None:
        raise ValueError("Nenhum livro encontrado com esse id.")

    return detalhes


def buscar_livros_por_termo(termo):
    termo = termo.strip()
    if not termo:
        raise ValueError("Nenhum termo digitado.")

    return estante.repository.buscar_livros(termo)


def editar_livro(livro_id, titulo, autor, paginas, ano_publicacao):
    """Valida e atualiza o livro pelo id. Dá erro se o id for inválido, os dados forem inválidos ou o livro não existir."""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")

    titulo, autor, paginas, ano_publicacao = validar_dados_livro(
        titulo, autor, paginas, ano_publicacao
    )

    atualizacao = estante.repository.atualizar_livro(
        livro_id, titulo, autor, paginas, ano_publicacao
    )
    if atualizacao == 0:
        raise ValueError("Nenhum livro encontrado com esse id.")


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


def registrar_inicio(livro_id, data_texto):
    """Valida o id e a data (DD/MM/AAAA) e grava o início da leitura. Dá erro se a data for inválida, futura ou se o livro não existir."""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")

    try:
        data = datetime.strptime(data_texto, "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("Data inválida. Use o formato DD/MM/AAAA.")

    if data > date.today():
        raise ValueError("A data de início não pode ser no futuro.")

    registro = estante.repository.registrar_inicio_leitura(
        livro_id, data.isoformat()
    )
    if registro == 0:
        raise ValueError("Nenhum livro encontrado com esse id.")


def registrar_fim(livro_id, data_texto):
    """Valida o id e a data (DD/MM/AAAA) e grava o fim da leitura. Dá erro se a data for inválida, futura, se o livro não existir, ou se o início não foi registrado ou é posterior ao término. Devolve quantos dias a leitura levou, contando o dia de início e término"""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")
    try:
        data = datetime.strptime(data_texto, "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("Data inválida. Use o formato DD/MM/AAAA.")
    
    if data > date.today():
        raise ValueError("A data de fim não pode ser no futuro.")
    
    datas = estante.repository.buscar_datas_leitura(livro_id)
    if datas is None:
        raise ValueError("Nenhum livro encontrado com esse id.")
    if datas[0] is None:
        raise ValueError("Registre a data de início antes do término.")
    inicio = date.fromisoformat(datas[0])
    if data < inicio:
        raise ValueError("A data de término não pode ser anterior à de início.")

    estante.repository.registrar_fim_leitura(livro_id, data.isoformat())

    dias = (data - inicio).days + 1
    return dias


def registrar_nota(livro_id, nota_texto):
    """Valida o id e a nota (1 a 5) e grava a avaliação. Dá erro se 
    a nota for inválida, se o livro não existir ou se ainda não 
    foi lido."""
    try:
        livro_id = int(livro_id)
    except ValueError:
        raise ValueError("O id deve ser um número inteiro.")
    try:
        nota = int(nota_texto)
    except ValueError:
        raise ValueError("A nota deve ser um número inteiro.")
    if not 1 <= nota <= 5:
        raise ValueError("A nota precisa ser entre 1 e 5.")
    datas = estante.repository.buscar_datas_leitura(livro_id)
    if datas is None:
        raise ValueError("Nenhum livro encontrado com esse id.")
    if datas[1] is None:
        raise ValueError("Só é possível dar nota a um livro lido.")
    estante.repository.registrar_avaliacao(livro_id, nota)


def obter_estatisticas():
    """Devolve as estatísticas da estante num dicionário: total, lidos, paginas (0 se nenhum lido) e media (arredondada, ou None se não houver notas)."""
    total, lidos, paginas, media = estante.repository.buscar_estatisticas()
    if paginas is None:
        paginas = 0
    if media is not None:
        media = round(media,1)
    return {
        "total": total,
        "lidos": lidos,
        "paginas": paginas,
        "media": media,
    }


def validar_ano(ano):
    """Devolve o ano como número. Se vier vazio ou None, usa o ano atual. Dá erro se não for inteiro."""
    if not ano:
        return date.today().year
    try:
        return int(ano)
    except ValueError:
        raise ValueError("O ano deve ser um número inteiro.")


def definir_meta(quantidade_texto, ano=None):
    """Define uma meta, se o ano for None, usa o ano atual. Dá erro se a quantidade não for inteira ou for menor que 1."""
    ano = validar_ano(ano)
    try:
        quantidade = int(quantidade_texto)
    except ValueError:
            raise ValueError("O número deve ser um valor inteiro.")
    if quantidade < 1:
        raise ValueError("A meta deve ser maior que zero.")
    estante.repository.salvar_meta(ano, quantidade)

    return ano
    


def obter_progresso_meta(ano=None):
    """Devolve um dicionário com ano, meta, lidos e faltam. Meta e faltam ficam None se a meta do ano não foi definida."""
    ano = validar_ano(ano)

    meta = estante.repository.buscar_meta(ano)
    lidos = estante.repository.contar_lidos_no_ano(ano)

    if meta is None:
        faltam = None
    else:
        meta = meta[0]
        faltam = max(meta - lidos, 0)
            
    return {
            "ano": ano,
            "meta": meta,
            "lidos": lidos,
            "faltam": faltam,
        }


def exportar_csv(caminho="estante.csv"):
    """Exporta todos os livros para um arquivo CSV. Devolve quantos foram exportados. Dá erro se a estante estiver vazia."""
    livros = estante.repository.listar_livros_completos()
    if not livros:
        raise ValueError("Nenhum livro para exportar.")
    
    with open(caminho, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id", "titulo", "autor", "paginas", "ano_publicacao", "data_inicio", "data_fim", "avaliacao"])
        escritor.writerows(livros)

    return len(livros)
    
        
    




    

