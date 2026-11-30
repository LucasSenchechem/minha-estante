# Especificação de Requisitos – Minha Estante

[← Voltar para o README](../README.md)

## 1. Visão geral

| | |
|---|---|
| **Objetivo** | Permitir que um leitor cadastre, organize e acompanhe os livros da sua biblioteca pessoal e o andamento das suas leituras. |
| **Usuário-alvo** | Uma pessoa que usa o sistema localmente no próprio computador. É monousuário. |
| **Tecnologias** | Python 3.10+ e SQLite. |

**Prioridades (método MoSCoW):**
- **Must**: obrigatório para a primeira versão
- **Should**: importante, mas o sistema funciona sem
- **Could**: desejável, se houver tempo

### Dados de um livro

| Campo | Obrigatório | Observação |
|---|---|---|
| Título | Sim | |
| Autor | Sim | |
| Número de páginas | Sim | Maior que zero |
| Ano de publicação | Não | Ver RN01 |
| Data de início da leitura | Não | Preenchida pelo RF08 |
| Data de término da leitura | Não | Preenchida pelo RF09 |
| Nota | Não | De 1 a 5, ver RN02 e RN03 |

### Glossário

- **Livro lido:** livro que possui data de término da leitura (RN06).

---

## 2. Requisitos Funcionais

### Gestão de livros

| ID | Requisito | Prioridade |
|---|---|---|
| RF01 | O sistema deve permitir **cadastrar** um livro com título, autor, número de páginas e ano de publicação (opcional). | Must |
| RF02 | O sistema deve **listar** todos os livros cadastrados. | Must |
| RF03 | O sistema deve **exibir** os detalhes de um livro específico. | Must |
| RF04 | O sistema deve permitir **editar** os dados de um livro. | Must |
| RF05 | O sistema deve permitir **excluir** um livro. | Must |
| RF06 | O sistema deve **impedir** o cadastro de livros duplicados, ou seja, com o mesmo título. | Should |
| RF07 | O sistema deve permitir **buscar** livros por título ou autor, sem diferenciar maiúsculas de minúsculas. | Must |

### Acompanhamento de leitura

| ID | Requisito | Prioridade |
|---|---|---|
| RF08 | O sistema deve permitir **registrar a data de início** da leitura de um livro. | Must |
| RF09 | O sistema deve permitir **registrar a data de término** da leitura, marcando o livro como lido. | Must |
| RF10 | O sistema deve permitir **atribuir uma nota** de 1 a 5 a um livro lido. | Must |

### Estatísticas e relatórios

| ID | Requisito | Prioridade |
|---|---|---|
| RF11 | O sistema deve **exibir** estatísticas: total de livros cadastrados, total de livros lidos, total de páginas lidas (soma das páginas dos livros lidos) e média das notas. | Should |
| RF12 | O sistema deve permitir **definir** uma meta anual de livros e mostrar o progresso em relação a ela, contando os livros com data de término no ano atual. | Could |
| RF13 | O sistema deve permitir **exportar** a estante para CSV. | Could |

---

## 3. Requisitos Não Funcionais

| ID | Categoria | Requisito |
|---|---|---|
| RNF01 | Usabilidade | Mensagens de erro devem ser compreensíveis para o usuário, por exemplo "Ano inválido: informe um valor entre 1450 e 2026", e nunca mostrar um traceback do Python. |
| RNF02 | Desempenho | Buscas e listagens devem responder em menos de 1 segundo com até 10.000 livros cadastrados. |
| RNF03 | Confiabilidade | Os dados devem persistir entre execuções, em um arquivo SQLite local. |
| RNF04 | Confiabilidade | As operações de escrita devem ser transacionais: em caso de erro, é feito rollback e nada fica pela metade. |
| RNF05 | Integridade | Todas as entradas do usuário devem ser validadas antes de serem gravadas. |
| RNF06 | Manutenibilidade | O código deve seguir uma arquitetura em camadas: interface, serviço, repositório e banco. |
| RNF07 | Manutenibilidade | O projeto deve ser versionado com Git, usando commits descritivos. |
| RNF08 | Portabilidade | O sistema deve rodar em Windows, macOS e Linux com Python 3.10 ou superior. |
| RNF09 | Documentação | O projeto deve ter um README com instruções de instalação, execução e testes. |
| RNF10 | Testabilidade | As regras de negócio e o acesso ao banco devem ter testes automatizados com pytest. |

---

## 4. Regras de Negócio

| ID | Regra |
|---|---|
| RN01 | O ano de publicação não pode ser maior que o ano atual. |
| RN02 | A nota deve ser um número inteiro entre 1 e 5. |
| RN03 | Só é possível atribuir nota a um livro lido. |
| RN04 | A data de início da leitura não pode ser uma data futura. |
| RN05 | A data de término não pode ser anterior à data de início nem uma data futura. Só é possível registrá-la se a data de início já tiver sido registrada. |
| RN06 | Um livro é considerado lido quando possui data de término da leitura. |

---

## 5. Histórico de alterações

| Versão | Alteração |
|---|---|
| 1.0 | Versão inicial dos requisitos. |
| 1.1 | Adicionado o ano de publicação ao cadastro (RF01), para que a RN01 tenha um campo a validar. Criados os requisitos de acompanhamento de leitura (RF08 a RF10) para registrar data de início, data de término e nota. Estatísticas e meta anual (RF11, RF12) passam a usar a data de término para identificar livros lidos. Adicionados o RNF10 (testes) e as regras RN02 a RN06. Requisitos renumerados. |
