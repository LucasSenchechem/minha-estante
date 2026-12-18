
from estante.services import (
    buscar_livros_por_termo,
    cadastrar_livros,
    editar_livro,
    obter_detalhes_do_livro,
    obter_estatisticas,
    obter_livros,
    registrar_fim,
    registrar_inicio,
    registrar_nota,
    remover_livro,
)


def menu_cadastrar():
    print("\n--- Cadastrar livro ---")
    titulo = input("Título: ")
    autor = input("Autor: ")
    paginas = input("Número de páginas: ")
    ano = input("Ano de publicação (opcional, Enter para pular): ")

    try:
        novo_id = cadastrar_livros(titulo, autor, paginas, ano)
        print(f"Livro cadastrado com Id: {novo_id}.")
    except ValueError as error:
        print(f"erro de cadastramento: {error}")


def menu_listar():
    print("\n--- Seus livros ---")
    livros = obter_livros()
    if not livros:
        print("Nenhum livro foi cadastrado ainda.")
    else:
        print("Sua coleção de livros:\n")
        for livro_id, titulo, autor, paginas, ano in livros:
            print(f"[{livro_id}] {titulo}, de {autor} ({paginas} págs., {ano or '-'})")


def executar():
    while True:
        print("\n=== MINHA ESTANTE ===")
        print("1 - Cadastrar livro.")
        print("2 - Listar livros.")
        print("3 - Remover livro.")
        print("4 - Ver detalhes do livro.")
        print("5 - Buscar livro.")
        print("6 - Editar livro.")
        print("7 - Iniciar leitura.")
        print("8 - Terminar leitura.")
        print("9 - Dar nota ao livro.")
        print("10 - Estatísticas.")
        print("0 - Sair.")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            menu_cadastrar()
        elif opcao == "2":
            menu_listar()
        elif opcao == "3":
            menu_remover()
        elif opcao == "4":
            menu_detalhes()
        elif opcao == "5":
            menu_buscar()
        elif opcao == "6":
            menu_editar()
        elif opcao == "7":
            menu_iniciar_leitura()
        elif opcao == "8":
            menu_finalizar_leitura()
        elif opcao == "9":
            menu_avaliar_livro()
        elif opcao == "10":
            menu_estatisticas()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Escolha uma opção válida.")


def menu_remover():
    print("\n--- Apagar livro ---")
    try:
        livro_id = input("id do livro: ")
        remover_livro(livro_id)
        print("Livro removido com sucesso!")
    except ValueError as error:
        print(f"Erro ao remover: {error}")


def menu_detalhes():
    print("\n--- Detalhes do livro ---")
    try:
        livro_id = input("id do livro: ")
        detalhes = obter_detalhes_do_livro(livro_id)
        
        livro_id, titulo, autor, paginas, ano = detalhes
        print(f"Título: {titulo}")
        print(f"Autor: {autor}")
        print(f"Páginas: {paginas}")
        print(f"Ano de publicação: {ano or '-'}")
    except ValueError as error:
        print(f"Erro ao obter detalhes: {error}") 


def menu_buscar():
    print("\n--- Buscar Livro ---")
    try:
        termo = input("Termo para pesquisa: ")
        busca = buscar_livros_por_termo(termo)
        if not busca:
            print("Nenhum livro encontrado.")
        else:
            for livro_id, titulo, autor, paginas, ano in busca:
                print(f"[{livro_id}] {titulo}, de {autor} ({paginas} págs., {ano or '-'})")
    except ValueError as error:
        print(f"Erro ao buscar: {error}")


def menu_editar():
    try:
        print("\n--- Editar livro ---")
        livro_id = input("id do livro: ")
        titulo = input("Título: ")
        autor = input("Autor: ")
        paginas = input("Páginas: ")
        ano_publicacao = input("Ano de publicação: ")
        editar_livro(livro_id, titulo, autor, paginas, ano_publicacao)
        print("Livro atualizado com sucesso!\n")
    except ValueError as error:
        print(f"Erro ao editar: {error}") 


def menu_iniciar_leitura():
    try:
        print("\n--- Registrar início da leitura ---")
        livro_id = input("Escreva o id do livro: ")
        data = input("Data de início (DD/MM/AAAA): ")
        registrar_inicio(livro_id, data)
        print("Leitura cadastrada com sucesso!")
    except ValueError as error:
        print(f"Erro ao iniciar a leitura: {error}")


def menu_finalizar_leitura():
    try:
        print("\n--- Registrar término da leitura ---")
        livro_id = input("Escreva o id do livro: ")
        data = input("Data de término (DD/MM/AAAA): ")
        dias = registrar_fim(livro_id, data)
        palavra = "dia" if dias == 1 else "dias"
        print(f"Leitura finalizada em {data}! Você levou {dias} {palavra}.")
    except ValueError as error:
        print(f"Erro ao terminar a leitura: {error}")


def menu_avaliar_livro():
    try:
        print("\n--- Registrar nota do livro ---") 
        livro_id = input("Escreva o id do livro: ")
        nota = input("Escreva a nota para o livro (1 a 5): ")
        registrar_nota(livro_id, nota)
        print(f"Nota do livro registrada: {nota}.")
    except ValueError as error:
        print(f"Erro ao registrar a nota: {error}")


def menu_estatisticas():
    print("\n--- Estatísticas ---")
    estatisticas = obter_estatisticas()
    print(f"Livros cadastrados: {estatisticas['total']}")
    print(f"Livros lidos: {estatisticas['lidos']}")
    print(f"Total de páginas lidas: {estatisticas['paginas']}")
    print(f"Média da nota dos livros lidos: {estatisticas['media'] or '-'}")


