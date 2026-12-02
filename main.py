from estante.database import criar_tabelas
from estante.services import cadastrar_livros, obter_livros

criar_tabelas()

testes = [
    ("Dom Casmurro", "Machado de Assis", "256", "1899"),   # válido
    ("Crime e Castigo", "Dostoiévski", "608", ""),         # válido, sem ano
    ("   ", "Autor", "100", ""),                           # título vazio
    ("Livro", "   ", "100", ""),                           # autor vazio
    ("Livro", "Autor", "-5", ""),                          # páginas negativas
    ("Livro", "Autor", "abc", ""),                         # páginas não numéricas
    ("Livro", "Autor", "100", "3000"),                     # ano no futuro
]

for titulo, autor, paginas, ano in testes:
    try:
        novo_id = cadastrar_livros(titulo, autor, paginas, ano)
        print(f"OK: '{titulo}' cadastrado com id {novo_id}")
    except ValueError as erro:
        print(f"ERRO: {erro}")

print()
for livro in obter_livros():
    print(livro)