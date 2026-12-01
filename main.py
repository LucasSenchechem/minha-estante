from estante.database import criar_tabelas
from estante.repository import inserir_livros, listar_livros

criar_tabelas()

novo_id = inserir_livros("Dom casmurro", "Machado de Assis", 256, 1899)
print("Iserido com o ID: ", novo_id)

inserir_livros("Crime e Castigo", "Dostoiévski", 608)  # sem ano: testa o None

for livro in listar_livros():
    print(livro)
