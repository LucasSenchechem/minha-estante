
from estante.services import cadastrar_livros, obter_livros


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
        print(f"erro de cadastramento: {error}.")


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
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            menu_cadastrar()
        elif opcao == "2":
            menu_listar()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Escolha uma opção válida.")








