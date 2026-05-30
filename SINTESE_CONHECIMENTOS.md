# 📋 Síntese de Conhecimentos — Projeto Text-to-SQL com LLMs

> Levantamento de todo o conhecimento aplicado e aprendido na criação do projeto **Consulta-Text-to-SQL**, organizado por área de competência para uso em currículo.

---

## 🎯 O que o projeto é (resumo de uma linha)

Uma ferramenta que traduz perguntas em **linguagem natural (português)** para **consultas SQL** executáveis, permitindo que usuários sem conhecimento técnico interroguem bancos MySQL/PostgreSQL — usando LLMs locais via Ollama, com interface em Jupyter Notebook.

---

## 1. 🤖 Inteligência Artificial / LLMs (núcleo do projeto)

| Conhecimento | Como foi aplicado |
|---|---|
| **Integração com LLMs** | Uso da plataforma **Ollama** para rodar modelos de linguagem **localmente** (sem custo de API, sem enviar dados a terceiros) |
| **Seleção/comparação de modelos** | Testou e comparou `codellama:7b-instruct` e `llama3:8b`, avaliando resultados similares entre eles |
| **Prompt Engineering** | Construção de prompts estruturados com: definição de papel (*system role* "especialista em SQL"), injeção de contexto (esquema do banco), restrições ("use apenas as tabelas fornecidas") e instrução de saída ("retorne APENAS a consulta SQL") |
| **Chat completion API** | Uso do `ollama.chat()` com mensagens estruturadas (`system` + `user`) |
| **Pós-processamento de saída de LLM** | Limpeza robusta da resposta — remoção de blocos markdown (` ```sql `) que os modelos costumam gerar |
| **Conceito de Text-to-SQL** | Domínio do problema de NL2SQL: traduzir intenção do usuário em SQL válido a partir do schema |
| **RAG simplificado / Context Injection** | Padrão de injetar dinamicamente o esquema do banco no prompt como contexto factual |

## 2. 🗄️ Bancos de Dados

| Conhecimento | Como foi aplicado |
|---|---|
| **Conectividade multi-SGBD** | Abstração para **MySQL** (`mysql-connector-python`) e **PostgreSQL** (`psycopg2`) numa única interface |
| **Database Introspection** | Extração dinâmica do esquema (sem hardcode): `SHOW TABLES`/`DESCRIBE` no MySQL e `information_schema` no PostgreSQL |
| **SQL nativo** | Conhecimento das diferenças de metadados entre SGBDs |
| **Execução de queries** | Execução de SQL e retorno de resultados estruturados |

## 3. 🐍 Python & Engenharia de Software

| Conhecimento | Como foi aplicado |
|---|---|
| **Programação Orientada a Objetos** | Classe `TextToSQLConverter` encapsulando a lógica de conversão |
| **Arquitetura modular** | Separação por responsabilidade única: `db_connection.py`, `schema_extractor.py`, `query_executor.py`, `text_to_sql.py` |
| **Pandas** | Uso de `pd.read_sql_query()` para retornar resultados como DataFrames uniformes |
| **Tratamento de erros** | `try/except` em todas as camadas, com fallbacks (ex: query de erro genérica, DataFrame de erro) e mensagens ao usuário |
| **Instrumentação/medição** | Medição de tempo de resposta do LLM (`time.time()`) |
| **Gerenciamento de ambiente** | Virtualenv (`.venv`), `requirements.txt`, registro de kernel `ipykernel` |
| **Documentação** | Docstrings consistentes em todas as funções; README detalhado |

## 4. 🖥️ Interface / UX

| Conhecimento | Como foi aplicado |
|---|---|
| **Jupyter / IPyWidgets** | Interface interativa com dropdowns, inputs, botões e áreas de output |
| **Programação orientada a eventos** | Callbacks (`on_botao_conectar_clicked`, `on_botao_consultar_clicked`) |
| **Design de UX** | *Progressive disclosure* (conexão obrigatória antes da consulta), exibição do schema, e **transparência** (mostra o SQL gerado para o usuário conferir) |

## 5. ⚙️ Ferramentas & Processo

| Conhecimento | Como foi aplicado |
|---|---|
| **Git/GitHub** | Versionamento do projeto |
| **Documentação técnica** | Relatório final acadêmico (PDF) + README com instalação multi-plataforma (Windows CMD/PowerShell, Linux/macOS) |
| **Setup multiplataforma** | Instruções de dependências de sistema (`libpq-dev`, `default-libmysqlclient-dev`) |

---

## 🛠️ Stack Técnico Resumido

- **Linguagem:** Python 3.8+
- **IA / LLM:** Ollama, `codellama:7b-instruct`, `llama3:8b`
- **Bancos de Dados:** MySQL (`mysql-connector-python`), PostgreSQL (`psycopg2-binary`)
- **Dados:** Pandas, NumPy
- **Interface:** Jupyter Notebook, IPyWidgets
- **Versionamento:** Git / GitHub

---

## 💡 Diferenciais para destacar no currículo

- **IA aplicada com privacidade**: LLM rodando *on-premise* (Ollama local) — relevante para empresas preocupadas com dados sensíveis.
- **Democratização de dados**: ponte entre usuários não-técnicos e bancos de dados.
- **Projeto end-to-end**: do front (widgets) ao back (Python) à IA (LLM) ao dado (SQL).

---

## ⚠️ Observação honesta (escopo real do projeto)

O projeto **não possui testes automatizados, Docker ou CI/CD** — a validação foi feita manualmente via notebook. Não é recomendado listar essas competências no currículo a partir deste projeto. Caso deseje, é possível **adicionar** alguma delas (ex.: suíte de testes com pytest ou um Dockerfile) para que possam ser incluídas legitimamente.

---

## ▶️ Próximo passo: Método XYZ

Cada item deste levantamento pode ser convertido em bullets de currículo no formato:

> *"Realizei [X], medido por [Y], fazendo [Z]."*

Áreas de vaga sugeridas para priorização dos pontos: **Engenheiro de IA**, **Engenheiro de Dados**, **Backend** ou **Full Stack**.
