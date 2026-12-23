import csv
from datetime import date, timedelta

import pytest

from estante.repository import buscar_avaliacao, buscar_datas_leitura
from estante.services import (
    buscar_livros_por_termo,
    cadastrar_livros,
    definir_meta,
    editar_livro,
    exportar_csv,
    obter_detalhes_do_livro,
    obter_estatisticas,
    obter_livros,
    obter_progresso_meta,
    registrar_fim,
    registrar_inicio,
    registrar_nota,
    remover_livro,
)


def teste_cadastrar_livro_valido():
    novo_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "1899")

    livros = obter_livros()
    assert len(livros) == 1
    assert livros[0] == (novo_id, "Dom Casmurro", "Machado de Assis", 256, 1899)


def teste_recusa_titulo_vazio():
    with pytest.raises(ValueError, match="O título é obrigatório."):
        cadastrar_livros("   ", "Autor", "100", "")

    assert obter_livros() == []


def teste_cadastra_livro_sem_ano():
    novo_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", None)

    livros = obter_livros()
    assert len(livros) == 1
    assert livros[0] == (novo_id, "Dom Casmurro", "Machado de Assis", 256, None)


def teste_recusa_autor_vazio():
    with pytest.raises(ValueError, match="O autor do livro é obrigatório."):
        cadastrar_livros("Dom Casmurro", "    ", "100", "")

    assert obter_livros() == []


def teste_recusa_paginas_negativas():
    with pytest.raises(
        ValueError, match="O número de páginas deve ser maior que zero."
    ):
        cadastrar_livros("Dom Casmurro", "Machado de Assis", "-5", "")

    assert obter_livros() == []


def teste_recusa_paginas_nao_numericas():
    with pytest.raises(
        ValueError, match="O número de páginas deve ser um número inteiro."
    ):
        cadastrar_livros("Dom Casmurro", "Machado de Assis", "abc", "")

    assert obter_livros() == []


def test_recusa_zero_paginas():
    with pytest.raises(
        ValueError, match="O número de páginas deve ser maior que zero."
    ):
        cadastrar_livros("Dom Casmurro", "Machado de Assis", "0", "")

    assert obter_livros() == []


def test_recusa_ano_no_futuro():
    proximo_ano = str(date.today().year + 1)
    with pytest.raises(ValueError, match="O ano de publicação não pode ser no futuro"):
        cadastrar_livros("Dom Casmurro", "Machado de Assis", "100", proximo_ano)

    assert obter_livros() == []


def test_remove_livro_existente():
    livro_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")

    remover_livro(str(livro_id))

    assert obter_livros() == []


def test_recusa_remover_id_nao_numerico():
    with pytest.raises(ValueError, match="O id deve ser um número inteiro"):
        remover_livro("abc")

def test_recusa_remover_id_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado"):
        remover_livro("999")


def test_exibe_detalhes_livro_existente():
    livro_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
   
    detalhes = obter_detalhes_do_livro(str(livro_id))

    assert detalhes == (livro_id, "Dom Casmurro", "Machado de Assis", 256, None)

def test_recusa_detalhes_id_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado"):
        obter_detalhes_do_livro(999)


def test_recusa_detalhes_id_nao_numerico():
    with pytest.raises(ValueError, match="O id deve ser um número inteiro"):
        obter_detalhes_do_livro("abc")


def test_busca_por_titulo_ou_autor():
    
    livro_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    cadastrar_livros("O Cortiço", "Aluísio Azevedo", "300", "")

    busca = buscar_livros_por_termo("machado")
    assert len(busca) == 1
    assert busca[0] == (livro_id, "Dom Casmurro", "Machado de Assis", 256, None)


def test_busca_sem_resultado():
    cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    assert buscar_livros_por_termo("kjdsdakahafk") == []


def test_recusa_busca_vazia():
    with pytest.raises(ValueError, match="Nenhum termo digitado."):
        buscar_livros_por_termo("  ")


def test_edita_livro_existente():
    livro_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    editar_livro(livro_id, "Dom Casmurro", "Chapeuzinho Vermelho", "6767", "")
    detalhes = obter_detalhes_do_livro(livro_id)
    assert detalhes == (livro_id, "Dom Casmurro", "Chapeuzinho Vermelho", 6767, None)


def test_recusa_editar_id_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado"):
        editar_livro("67", "Dom Casmurro", "Chapeuzinho Vermelho", "6767", "")


def test_recusa_editar_id_nao_numerico():
    with pytest.raises(ValueError, match="O id deve ser um número inteiro"):
            editar_livro("abc","Cronicas de Narnia", "Machado de Assis", "256", "")


def test_recusa_editar_com_titulo_vazio():
    livro_id = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    with pytest.raises(ValueError, match="O título é obrigatório."):
        editar_livro(livro_id, "", "Machado de Assis", "256", "")

    assert obter_detalhes_do_livro(livro_id) == (livro_id, "Dom Casmurro", "Machado de Assis", 256, None)


def test_recusa_cadastro_duplicado():
    cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    with pytest.raises(ValueError, match="Já existe um livro com esse título."):
        cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
        assert len(obter_livros()) == 1

def test_recusa_duplicado_com_maiusculas_e_espacos():
    cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    with pytest.raises(ValueError, match="Já existe um livro com esse título."):
        cadastrar_livros("  dom Casmurro   ", "Machado de Assis", "256", "")
    assert len(obter_livros()) == 1

def test_permite_titulos_diferentes():
    cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "")
    cadastrar_livros("Memórias do Subsolo", "Dostoievisky", "67", "")
    
    assert len(obter_livros()) == 2


def test_registra_inicio_com_data_valida():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "01/12/2026")
    assert buscar_datas_leitura(livro_id) == ("2026-12-01", None)


def test_aceita_inicio_hoje():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    hoje = date.today()
    registrar_inicio(livro_id, hoje.strftime("%d/%m/%Y"))

    assert len(obter_livros()) == 1


def test_recusa_inicio_no_futuro():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    with pytest.raises(ValueError, match="A data de início não pode ser no futuro."):
        amanha = date.today() + timedelta(days=1)
        registrar_inicio(livro_id, amanha.strftime("%d/%m/%Y"))
    assert len(obter_livros()) == 1


def test_recusa_data_em_formato_invallido():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    with pytest.raises(ValueError, match="Data inválida. Use o formato DD/MM/AAAA."):
        registrar_inicio(livro_id, "2026-12-01")
    assert len(obter_livros()) == 1


def test_recusa_inicio_em_livro_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado"):
        registrar_inicio("67", "26/11/2026")


def test_registra_fim_e_grava_datas():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "15/04/2026")
    dias = registrar_fim(livro_id, "15/05/2026")
    assert buscar_datas_leitura(livro_id) == ("2026-04-15", "2026-05-15")
    assert dias == 31


def test_aceita_fim_no_mesmo_dia_do_inicio():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "15/04/2026")
    dias = registrar_fim(livro_id, "15/04/2026")
    assert buscar_datas_leitura(livro_id) == ("2026-04-15", "2026-04-15")
    assert dias == 1


def test_recusa_fim_sem_inicio():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    with pytest.raises(ValueError, match="Registre a data de início antes do término."):
        registrar_fim(livro_id, "15/04/2026")
    assert buscar_datas_leitura(livro_id) == (None, None)


def test_recusa_fim_antes_do_inicio():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "10/12/2026")
    with pytest.raises(ValueError, match="A data de término não pode ser anterior à de início."):
        registrar_fim(livro_id, "01/12/2026")
    assert buscar_datas_leitura(livro_id) == ("2026-12-10", None)


def test_recusa_fim_no_futuro():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", 
    "141", "1000")
    amanha = date.today() + timedelta(days=1)
    registrar_inicio(livro_id, "10/12/2026")
    with pytest.raises(ValueError, match="A data de fim não pode ser no futuro."):
        registrar_fim(livro_id, amanha.strftime("%d/%m/%Y"))
    assert buscar_datas_leitura(livro_id) == ("2026-12-10", None)


def test_recusa_fim_em_livro_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado"):
        registrar_fim(67, "01/12/2026")


def test_registra_nota_em_livro_lido():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "10/12/2026")
    registrar_fim(livro_id, "11/12/2026")
    registrar_nota(livro_id, "5")
    assert buscar_avaliacao(livro_id) == (5,)


def test_aceita_notas_limite():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    livro_id1 = cadastrar_livros("Dom Casmurro", "Machado de Assis", "256", "2000")
    
    registrar_inicio(livro_id, "10/12/2026")
    registrar_fim(livro_id, "11/12/2026")
    registrar_nota(livro_id, "1")
    assert buscar_avaliacao(livro_id) == (1,)

    registrar_inicio(livro_id1, "10/11/2026")
    registrar_fim(livro_id1, "10/12/2026")
    registrar_nota(livro_id1, "5")
    assert buscar_avaliacao(livro_id1) == (5,)


def test_recusa_nota_fora_do_intervalo():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "10/12/2026")
    registrar_fim(livro_id, "11/12/2026")
    with pytest.raises(ValueError, match="A nota precisa ser entre 1 e 5."):
        registrar_nota(livro_id, "6")
    assert buscar_avaliacao(livro_id) == (None,)

    with pytest.raises(ValueError, match="A nota precisa ser entre 1 e 5."):
        registrar_nota(livro_id, "0")
    assert buscar_avaliacao(livro_id) == (None,)


def test_recusa_nota_nao_inteira():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "10/12/2026")
    registrar_fim(livro_id, "11/12/2026")
    with pytest.raises(ValueError, match="A nota deve ser um número inteiro."):
        registrar_nota(livro_id, "abc")
    assert buscar_avaliacao(livro_id) == (None,)


def test_recusa_nota_em_livro_nao_lido():
    livro_id = cadastrar_livros("A Arte da Guerra", "Sun Tzu", "141", "1000")
    registrar_inicio(livro_id, "10/12/2026")
    with pytest.raises(ValueError, match="Só é possível dar nota a um livro lido."):
        registrar_nota(livro_id, "3")
    assert buscar_avaliacao(livro_id) == (None,)


def test_recusa_nota_em_livro_inexistente():
    with pytest.raises(ValueError, match="Nenhum livro encontrado com esse id."):
        registrar_nota("999", "5")


def cadastrar_lido(titulo, paginas, nota=None):
    """Ajuda dos testes: cadastra um livro e o marca como lido (e avaliado, se tiver nota)."""
    livro_id = cadastrar_livros(titulo, "Autor Teste", paginas, "")
    registrar_inicio(livro_id, "01/12/2026")
    registrar_fim(livro_id, "05/12/2026")
    if nota is not None:
        registrar_nota(livro_id, nota)
    return livro_id

def test_estatisticas_estante_vazia():
    estatisticas = obter_estatisticas()
    assert estatisticas == {"total": 0, "lidos": 0, "paginas": 0, "media": None}

def test_estatisticas_contam_so_livros_lidos():
    livro_id = cadastrar_lido("Arte da Guerra", "100",)
    
    cadastrar_livros("Sociedade do Cansaco", "Han", "141", "1000")
    registrar_inicio(livro_id, "26/01/2026")

    cadastrar_livros("Biblia", "Jesus", "141", "1000")

    estatisticas = obter_estatisticas()
    assert estatisticas == {"total": 3, "lidos": 1, "paginas": 100, "media": None}


def test_estatisticas_media_ignora_sem_nota_e_arredonda():
    cadastrar_lido("Biblia", "1000", "5")
    cadastrar_lido("Arte da Guerra", "120", "4")
    cadastrar_lido("Pai rico, Pai pobre", "200", "4")
    cadastrar_lido("O peregrino", "200",)

    estatistica = obter_estatisticas()
    assert estatistica == {"total": 4, "lidos": 4, "paginas": 1520, "media": 4.3}


def test_progresso_sem_meta():
    cadastrar_lido("Arte da Guerra", "120", "4")
    progresso = obter_progresso_meta(2026)
    assert progresso == {"ano": 2026, "meta": None , "lidos": 1, "faltam": None}


def test_define_meta_e_mostra_progresso():
    definir_meta("12", 2026)
    cadastrar_lido("Arte da Guerra", "120", "4")
    cadastrar_lido("Pai rico, Pai pobre", "200", "4")
    cadastrar_lido("O peregrino", "200",)
    meta = obter_progresso_meta(2026)

    assert meta == {"ano": 2026, "meta": 12 , "lidos": 3, "faltam": 9}

    
def test_conta_so_lidos_do_ano():
    cadastrar_lido("O peregrino", "200",)
    livro_id = cadastrar_livros("Biblia", "Jesus", "141", "1000")
    registrar_inicio(livro_id, "26/01/2025")
    registrar_fim(livro_id, "05/12/2025")
    livro_id1 = cadastrar_livros("Sociedade do Cansaco", "Han", "141", "1000")
    registrar_inicio(livro_id1, "26/01/2026")
    progresso = obter_progresso_meta(2026)
    assert progresso == {"ano": 2026, "meta": None, "lidos": 1,"faltam": None }


def test_meta_batida_faltam_zero():
    cadastrar_lido("Biblia", "1000", "5")
    cadastrar_lido("Arte da Guerra", "120", "4")
    definir_meta("1", 2026)
    progresso = obter_progresso_meta(2026)
    assert progresso == {"ano": 2026, "meta": 1, "lidos": 2,"faltam": 0 }


def test_redefinir_meta_substitui():
    definir_meta("12", 2026)
    definir_meta("20", 2026)
    progresso = obter_progresso_meta(2026)
    assert progresso["meta"] == 20


def test_recusa_meta_invalida():
    with pytest.raises(ValueError, match="O número deve ser um valor inteiro."):
        definir_meta("abc", 2026)
    with pytest.raises(ValueError, match="A meta deve ser maior que zero."):
            definir_meta("0", 2026)
    
    assert obter_progresso_meta(2026)["meta"] is None


def test_recusa_ano_invalido():
     with pytest.raises(ValueError, match="O ano deve ser um número inteiro."):    
        definir_meta("12", "abc")


def test_exporta_livros_para_csv(tmp_path):
    livro_id = cadastrar_lido("Pai Rico, Pai Pobre", "200", "4")
    caminho = tmp_path / "teste.csv"
    quantidade = exportar_csv(caminho)
    with open(caminho, newline="", encoding="utf-8-sig") as arquivo:
        linhas = list(csv.reader(arquivo))
    assert quantidade == 1
    assert linhas[0] == ["id", "titulo", "autor", "paginas", "ano_publicacao", "data_inicio", "data_fim", "avaliacao"]
    assert linhas[1] == [str(livro_id), "Pai Rico, Pai Pobre", "Autor Teste", "200", "", "2026-12-01", "2026-12-05", "4"]    


def test_exporta_todos_os_livros(tmp_path):
    cadastrar_lido("Biblia", "1000", "5")
    cadastrar_lido("Arte da Guerra", "120", "4")
    cadastrar_lido("Pai Rico, Pai Pobre", "200", "4")
    caminho = tmp_path / "teste.csv"
    quantidade = exportar_csv(caminho)
    with open(caminho, newline="", encoding="utf-8-sig") as arquivo:
         linhas = list(csv.reader(arquivo))
    assert quantidade == 3
    assert linhas[0] == ["id", "titulo", "autor", "paginas", "ano_publicacao", "data_inicio", "data_fim", "avaliacao"]
    assert len(linhas) == 4


def test_recusa_exportar_estante_vazia(tmp_path):
    caminho = tmp_path / "teste.csv"
    with pytest.raises(ValueError, match="Nenhum livro para exportar."):
        exportar_csv(caminho)
    assert not caminho.exists()
       

    


