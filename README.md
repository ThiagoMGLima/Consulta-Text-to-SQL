# Projeto Text-to-SQL com LLMs

Este projeto apresenta uma ferramenta que traduz linguagem natural em consultas SQL, permitindo que usuários interajam com bancos de dados MySQL ou PostgreSQL por meio de perguntas em linguagem natural. A solução utiliza Grandes Modelos de Linguagem (LLMs), através da plataforma Ollama, para realizar a conversão e apresenta uma interface interativa em um notebook Jupyter.

## Visão Geral

[cite\_start]O objetivo principal é simplificar o acesso a dados para usuários sem conhecimento técnico em SQL. [cite: 7] A aplicação conecta-se a um banco de dados, extrai seu esquema e utiliza um LLM para converter uma pergunta do usuário (ex: "quantos clientes estão cadastrados?") na consulta SQL correspondente (ex: `SELECT COUNT(*) FROM clientes;`).

## Arquitetura

[cite\_start]A arquitetura do projeto é composta pelos seguintes componentes: [cite: 10]

  * [cite\_start]**Interface Interativa:** Um notebook Jupyter (`.ipynb`) com widgets que permitem ao usuário inserir as credenciais do banco de dados, fazer perguntas e visualizar os resultados. [cite: 12, 17]
  * [cite\_start]**Módulo de Conexão:** Funções para estabelecer a conexão com bancos de dados MySQL e PostgreSQL. [cite: 13]
  * [cite\_start]**Extrator de Esquema:** Ferramentas para extrair e descrever a estrutura do banco de dados (tabelas e colunas). [cite: 13]
  * [cite\_start]**Conversor Text-to-SQL:** Um componente central que utiliza a plataforma Ollama para enviar a pergunta do usuário e o esquema do banco a um LLM e receber a consulta SQL. [cite: 11, 16]
  * [cite\_start]**Executor de Consultas:** Um módulo que executa a consulta SQL gerada no banco de dados e retorna os resultados. [cite: 14]

[cite\_start]Os modelos de linguagem utilizados e que apresentaram resultados similares foram o `codellama:7b-instruct` e `lamma3:8b`. [cite: 8]

## Pré-requisitos

Antes de iniciar, garanta que os seguintes pré-requisitos sejam atendidos:

  * [cite\_start]**Python:** Versão 3.8 ou superior. [cite: 21]
  * [cite\_start]**Ollama:** Deve estar instalado e em execução na máquina local. [cite: 22]
  * [cite\_start]**Banco de Dados:** Acesso a uma instância de banco de dados MySQL ou PostgreSQL. [cite: 23]
  * **Dependências do Sistema (Linux):** Para sistemas baseados em Debian/Ubuntu, pode ser necessário instalar pacotes de desenvolvimento:
    ```bash
    sudo apt-get install python3-dev libpq-dev default-libmysqlclient-dev
    ```

## Instalação

Siga os passos abaixo para configurar o ambiente do projeto:

1.  **Clone ou faça o download do projeto.**

2.  **Crie e ative um ambiente virtual:**

      * **Windows (CMD):**

        ```bash
        python -m venv .venv
        .\.venv\Scripts\activate.bat
        ```

      * **Windows (PowerShell):**

        ```powershell
        python -m venv .venv
        .\.venv\Scripts\Activate.ps1
        ```

        [cite\_start]*Observação: Caso encontre um erro de permissão no PowerShell, execute o comando: `Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process`.* [cite: 61]

      * **Linux/macOS:**

        ```bash
        python3 -m venv .venv
        source .venv/bin/activate
        ```

3.  **Instale as dependências Python:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure o kernel do Jupyter:**
    Este passo permite que o notebook Jupyter utilize o ambiente virtual que acabamos de criar.

    ```bash
    python -m ipykernel install --user --name textosql_env --display-name="Text-to-SQL"
    ```

## Execução

1.  **Inicie o servidor Ollama:** Certifique-se de que o Ollama esteja em execução e que o modelo desejado (ex: `codellama:7b-instruct`) tenha sido baixado.

    ```bash
    ollama serve
    ```

2.  **Inicie o Notebook Jupyter:**
    No terminal, com o ambiente virtual ativado, execute:

    ```bash
    jupyter notebook
    ```

3.  **Abra e execute o notebook:**

      * No seu navegador, abra o arquivo `text_to_sql_notebook.ipynb`.
      * [cite\_start]No canto superior direito, certifique-se de que o kernel selecionado é o **"Text-to-SQL"**. [cite: 52]
      * [cite\_start]Execute todas as células do notebook (pelo menu `Cell > Run All`). [cite: 53]

## Como Usar

Após executar o notebook, uma interface interativa será exibida com os seguintes campos:

1.  [cite\_start]**Configurações de Conexão:** [cite: 55]

      * **Banco de dados:** Selecione `MySQL` ou `PostgreSQL`.
      * **Host:** Insira o endereço do servidor do banco de dados (ex: `localhost`).
      * **Usuário:** O nome de usuário para a conexão.
      * **Senha:** A senha do usuário.
      * **Banco:** O nome do banco de dados ao qual deseja se conectar.

2.  **Conectar:**

      * [cite\_start]Após preencher os dados, clique no botão **"Conectar"**. [cite: 56]
      * O sistema tentará se conectar e, se bem-sucedido, exibirá o esquema das tabelas encontradas.

3.  **Consulta em Linguagem Natural:**

      * [cite\_start]No campo **"Pergunta"**, digite a sua consulta em português (ex: "liste todos os produtos e seus preços" ou "qual o número total de pedidos?"). [cite: 57]

4.  **Executar:**

      * [cite\_start]Clique no botão **"Executar"**. [cite: 58]
      * A aplicação enviará a pergunta ao LLM, que retornará o comando SQL correspondente.
      * [cite\_start]O SQL gerado será exibido, executado no banco de dados, e o resultado será apresentado em formato de tabela. [cite: 58]

## Estrutura dos Arquivos

  * [cite\_start]`Relatório Projeto Final - BD.pdf`: Documento com a descrição detalhada do projeto, seus autores e guias. [cite: 2]
  * [cite\_start]`requirements.txt`: Lista de todas as bibliotecas Python necessárias para o projeto. [cite: 1]
  * `text_to_sql_notebook.ipynb`: O notebook Jupyter que serve como a interface principal da aplicação.
  * `text_to_sql.py`: Módulo contendo a classe `TextToSQLConverter`, responsável por interagir com a API do Ollama.
  * `db_connection.py`: Script com a função para conectar aos bancos de dados.
  * `schema_extractor.py`: Script com funções para extrair e formatar o esquema do banco de dados.
  * `query_executor.py`: Módulo para executar a consulta SQL e retornar os resultados em um DataFrame.
