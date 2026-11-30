# 📚 Minha Estante

Projeto pessoal focado em desenvolvimento em **Python** + **banco de dados (SQLite)**.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![SQLite](https://img.shields.io/badge/database-SQLite-lightgrey)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

---

## 📖 Sobre o projeto

Estou finalizando meu primeiro ano do curso de Engenharia de Software e decidi aprimorar meus conhecimentos durante as férias criando um projeto sozinho.

O **Minha Estante** é um sistema para cadastrar e acompanhar os livros da minha biblioteca pessoal. Para cada livro, guardo:

- nome da obra
- autor
- número de páginas
- ano de publicação
- data em que iniciei e terminei a leitura
- nota

Para o back-end, utilizo **Python**. Para o banco de dados, utilizo o **SQLite**, com foco em aprendizado. Em projetos futuros, pretendo expandir meus conhecimentos na área de armazenamento de dados.

### 🤖 Sobre o uso de IA

Utilizo Inteligência Artificial como **apoio** neste projeto, já que estou aprendendo ferramentas e métodos novos. Porém, **todo o código e toda a estrutura do banco de dados são escritos por mim**.

---

## ✨ Funcionalidades

- [ ] Cadastrar livros
- [ ] Listar livros
- [ ] Exibir detalhes de um livro
- [ ] Editar livros
- [ ] Excluir livros
- [ ] Buscar livros por título ou autor
- [ ] Registrar início e término da leitura
- [ ] Dar nota (1 a 5) aos livros lidos
- [ ] Exibir estatísticas de leitura
- [ ] Definir meta anual de leitura
- [ ] Exportar a estante para CSV

> A especificação completa está em [`minha-estante/REQUISITOS.md`](minha-estante/REQUISITOS.md).

---

## 🛠 Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.10+ | Linguagem principal |
| SQLite (`sqlite3`) | Banco de dados local |
| pytest | Testes automatizados |
| Git | Versionamento |

---

## 🏛 Arquitetura

O projeto segue uma **arquitetura em camadas**:

```
┌─────────────────────┐
│   Interface (CLI)   │  menus, entrada e saída
├─────────────────────┤
│      Serviço        │  validações e regras de negócio
├─────────────────────┤
│    Repositório      │  consultas SQL (CRUD)
├─────────────────────┤
│   Banco (SQLite)    │  conexão e criação das tabelas
└─────────────────────┘
```

---

## 📂 Estrutura de pastas

```
MINHA-ESTANTE/
├── estante/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── tests/
├── docs/
│   └── REQUISITOS.md
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Como executar

### Pré-requisitos
- Python 3.10 ou superior
- Git

### Passo a passo

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/minha-estante.git
   cd minha-estante
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Linux/macOS
   .venv\Scripts\activate           # Windows
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute:
   ```bash
   python main.py
   ```

O banco de dados é criado automaticamente na primeira execução.

---

## 🧪 Como testar

```bash
pytest
```

---

## 🗺 Roadmap

- [x] Levantamento de requisitos
- [ ] **v1.0:** cadastro, listagem, detalhes, edição, exclusão, busca, datas de leitura e nota
- [ ] **v1.1:** bloqueio de duplicados e estatísticas
- [ ] **v1.2:** meta anual e exportação para CSV

---

## 👤 Autor

**Lucas Van Santen Senchechem**
Estudante de Engenharia de Software
[GitHub](https://github.com/LucasSenchechem) · [LinkedIn][(https://linkedin.com/in/SEU-USUARIO)](https://www.linkedin.com/in/lucas-senchechem-57a14a40b/)
