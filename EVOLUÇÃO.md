# Evolução do projeto:

### 30/11/2026
Início do projeto, tive a ideia, comecei a fazer as primeiras etapas, criação do repositório no Github, criacao dos requisitos e arrumar o repositório em si. Utilizei o Claude para me ajudar a arrumar o Github e a pensar nos requisitos e regras de negócio necessárias.

### 01/12/2026
Segundo dia, comecei a configurar meu ambiente, foi muito dificil configurar tudo. Sem a ajude do Claude, nada sairia do papel, aprendi a usar o Terminal do Mac, o Bash, etc. 

Partindo para a parte do código, configurei o Main, a pasta do Database e do Repository. Algumas coisas são muito novas para mim, mas já notei um grande aprendizado ao sair da bolha e me desafiar a fazer algo além das minhas capacidades. Não é facil, está confuso, mas estou vendo que vou conseguir tirar bons ensinos daqui. 

Achei legal aprender a fazer commits pelo Bash, a conectar com o "Import" funções de outros códigos dentro do mesmo File, e ver um Banco de Dados trabalhando junto ao código.

No final do dia, meu exemplo funcionou, cadastrei dois livros, com autor etc dentro do banco de dados.

### 02/12/2026
Terceiro dia, hoje mexi na pasta _services.py_. Pelo o que eu estudei, ela fará a conexão entre a interface e o banco de dados. Hoje, já tive uma maior familiaridade com o Terminal, já estou tendo uma evolução nos atalhos do teclado e aprendendo cada vez mais sobre a linguagem _Python_. Aprendi na prática o ValueError, uma boa funcao para eu me aprofundar e tive alguns erros de _Indentação_, isso foi bom para eu melhorar meus conhecimentos.

Hoje, fiz menos coisas, mas já notei uma evolução na minha percepção dentro do ambiente de desenvolvimento, espero melhorar cada dia mais.

### 03/12/2026
Quarto dia, hoje, eu escrevi muito mais código manual, foi bom para eu decorar a sintaxe de Python, treinar minha lógica sem IA e aprender com meus erros. Me deparei com problemas de código que eu não sabia resolver ao certo, mas fiz do jeito que achava que estava correto e pedi para o Claude me corrigir depois. 

Estou começando a entender cada vez mais a arquiteta do projeto: o Main sendo, literalmente, a parte principal do código, database.py sendo a ponte entre o código e o banco de dados, o repository.py conecta as informações que vem e vão do banco de dados com as funções que o usuário tem em services.py e o cli.py é a interface do usuário com as funções que o programa exerce, como cadastras, listar etc.

Estou gostando do resultado, hoje ja consegui cadastrar e listar livros. Estou aprendendo bastante.

### 04/12/2026
Hoje não fiz muita coisa, no cronograma feito pelo Claude, realizamos a construção de 8 testes automáticos, como: não permitir cadastro sem autor e título, questão das páginas e da data de publicação. Tudo conforme os requesitos.

A sintaxe hoje foi mais robusta, teve coisas que não entendi, mas, em resumo, o que eu fiz hoje, com as minhas palavras, foi criar 8 testes automáticos para testar o sistema sem o usuário precisar testa-lo. Ainda estou me batendo para decorar a questão do terminal, decorar o git push, git pull, etc, mas acredito que isso venha com o tempo.

### 07/12/2026
Esqueci de escrever no dia kkkkkk, mas ontem foi um dia corrido, não fiz muitas coisas e não consegui escrever porque tive que sair correndo do trabalho.

### 08/12/2026
Hoje eu instalei a função _Remover Livro_ para os usuários. Atualizei o código do Cli.py, do Services.py e arrumei alguns erros da parte dos testes.

De aprendizado, aprendi quando usar o _Print_ ou o _Raise_, o print so mostra qual o erro que já esta escrito em outro lugar, já o Raise mostra o erro em si. No Services, usamos o Raise, no Cli, usamos um simples print usando o _as error_.

Hoje, assinei o meu Claude Code próprio, espero que me auxilie ainda mais nesse processo.

### 09/12/2026
Não deu tempo de novo de escrever, estou escrevendo um dia depois, mas implementei a funcao de ver detalhes do livro no menu, usando o repository e o cli. Foi mais tranquilo, estou pegando o jeito.

### 10/12/2026
Estou deixando para trabalhar no projeto so na ultima hora do meu trabalho, lado bom é que ela passa rápido dai kkkkkk, mas lado ruim que eu faco tudo correndo e não aproveito direito, para amanha, vou fazer isso antes.

Hoje, trabalhei o RF07 que consiste em buscar por termos os livros, tanto autor como título, usei o LIKE do SQL, fiz 3 testes, editei o repository e o cli e fiz o menu, nao testei por mim mesmo, mas faco isso amanha.

### 11/12/2026
hoje eu fiz o RF04, que consistia em editar um livro ja cadastrado. Confesso que não foi facil, mexe com muitas coisas, muitos parâmetros dentro das funções e deu muitos erros dentro do meu código. Mas é isso, vivendo e aprendendo!

### 12/12/2026
Hoje é sábado, peguei algo leve pra fazer, fiz o RF06, onde não deixa dois livros serem cadastrados com o mesmo título. Foi rapidinho até, não precisei mexer no Cli.py, mas me bati na parte dos testes.

### 14/12/2026
Hoje eu fiz o RF08: começar uma leitura. A sintaxe hoje foi bem tranquila, fiz as 4 etapasÇ repository, services, tests_services e o cli. A maior mudança foi mexer com datas usando o _dataimport_. Mas, de resto, foi um dia tranquilo, muito legal ver minha evolução no Python, usando funções, try and except etc.

### 15/12/2026
Ontem eu fiz o RF08, sobre o inicio de leituras, hoje, fiz o RF09 que termina as leituras, falei para o Claude que eu quero poder calcular quanto tempo demorou essa leitura, vou fazer isso no futuro. Hoje foi tranquilo, única coisa chata foi lidar com datas (foi bem chato). Mas ultimamente tudo tem sido replicacao de código, o que tem me ajudado a decorar sintaxes, poucas coisas diferem de uma funcao para outra.

No mais, tudo tranquilo, quero terminar esse projeto logo e ve-lo pronto para uso.

### 16/12/2026
Hoje fiz o RF10, dar notas aos livros. A parte que eu mais tive que prestar atenção hoje era as _Bussines Rules_ do meu projeto. Livros só podiam ter notas de 1 a 5, só leituras terminadas podiam ter notas atribuídas e de resto, tudo replicação de código.

Estou decorando as sintaxes, estou tendo cada vez menos erros, e gostando muito de resultado. Bora para mais!

### 17/12/2026
Cara, hoje foi dificil. Fiz a parte das estatísticas, e para variar, os testes me pegaram de jeito. Me bati muito, errei muito, mas deu pra aprender bastante.
Hoje, usei o SQL para fazer "contas" para mim: quantos livros cadastrados, quantas paginas lidas no total, nota media dos livros etc. Essa parte foi tranquila, sinto certa facilidade em mexer com SQL.
Pretendo fazer mais coisas ainda no dia de hoje, mas caso não faca, esse foi o dia de hoje, ja foi um longo dia.

### 22/12/2026
Estive viajando, não consegui fazer praticamente nada durante a viagem, e acredito que não vou conseguir fazer muita coisa nesse fim de ano. Mas, hoje eu fiz o RF12, definir e ver o progresso de metas. 
Foi um dos RFs mais longos, demorou um pouco, foi meio cansativo, mas deu pra aprender muita coisa.

### 23/12/2026
Consegui terminar todos os RFs antes de 2027! Hoje, fiz o RF13, que cria a funcao de exportar a estante em um csv. Eu tinha visto pouca coisa de arquivos na faculdade e no CS50, mas sempre me chamou a atenção, e não foi diferente nesse projeto.
Esse foi o Requesito mais legal do programa, acho que vai ser um grande diferencial dele, muito legal voce escrever "open estante.csv" no Bash e ele abrir um csv bonitinho. A sintaxe de mexer com arquivos é mais complicada, recorri muito a IA, mas o que importa e aprender a utilizar, agora só falta alguns detalhes para o projeto.
