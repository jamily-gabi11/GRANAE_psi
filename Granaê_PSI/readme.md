# GRANAÊ — Controle Financeiro para Jovens

O **GRANAÊ** é uma plataforma web gratuita de controle financeiro pessoal voltada para jovens e estudantes (incluindo menores de 18 anos e pessoas sem conta bancária), desenvolvida no **IFRN — Campus Caicó** no Curso Técnico Integrado em Informática para Internet.

Este repositório apresenta o recorte funcional entregue para as disciplinas integradas de **Programação de Sistemas para Internet (PSI)** e **Banco de Dados** (entrega em 18/12/2026), focado no gerenciamento de receitas, despesas, categorias, filtros e resumo financeiro com persistência real em banco de dados.


## Tecnologias utilizadas

- **Back-end:** Python, Flask (`3.0.3`) e Werkzeug (`3.0.3`)
- **ORM e Banco de Dados:** SQLAlchemy (`2.0.36`) e SQLite (`granaê.db`)
- **Front-end:** HTML5, CSS3, JavaScript puro e templates Jinja2

## Funcionalidades

- **Autenticação e sessão:** cadastro de usuários (com validação de e-mail único e senha mínima de 8 caracteres), login e logout, com senhas armazenadas em hash criptográfico (`generate_password_hash` / `check_password_hash`) e proteção das páginas internas via sessão do Flask.
- **Gestão de categorias:** cadastro e listagem de categorias financeiras com nome, tipo padrão (`receita` ou `despesa`) e contagem automática de lançamentos vinculados.
- **CRUD completo de lançamentos:** cadastro, listagem, edição e exclusão (via `POST`) de receitas e despesas, exibindo o nome da categoria relacionada na tabela (e não apenas o ID numérico) e garantindo isolamento por usuário na edição e na exclusão.
- **Busca e filtragem:** pesquisa textual parcial sem distinção entre maiúsculas e minúsculas (`ilike`), além de filtros combináveis por tipo (`receita` ou `despesa`) e por categoria.
- **Resumo financeiro:** exibição de saldo atual, total de entradas, total de saídas e quantidade de transações, calculados sempre sobre todos os lançamentos do usuário logado (independentemente dos filtros aplicados na tabela).
- **Validações e feedback:** bloqueio de campos vazios ou preenchidos apenas com espaços, conversão e validação de valores monetários no padrão brasileiro (ex.: `85,50` ou `1.250,50`) exigindo valores maiores que zero, validação de data (`AAAA-MM-DD`) e alertas visuais de erro e sucesso (`flash`).

## Como executar

### 1. Clone o repositório

```bash
git clone [https://github.com/jamily-gabi11/GRANAE_psi.git](https://github.com/jamily-gabi11/GRANAE_psi.git)
cd GRANAE_psi
```

### 2. Acesse a pasta principal da aplicação

Entre na pasta que contém o arquivo `app.py`.

### 3. Crie e ative um ambiente virtual (recomendado)

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Popule o banco de dados com dados de demonstração (opcional)

```bash
python seed.py
```

O script `seed.py` é idempotente (evita duplicidade se for executado mais de uma vez), cria o banco SQLite `granaê.db` caso ainda não exista e insere **1 usuário**, **7 categorias** e **7 lançamentos** fictícios (totalizando **R$ 3200,00** em entradas, **R$ 1735,00** em saídas e **R$ 1465,00** de saldo).

- **E-mail de teste:** `Joaildo@granae.local`
- **Senha de teste:** `psi1234` *(funciona no login por ter sido gravada diretamente pelo `seed.py`; novos cadastros pela rota `/cadastro` exigem no mínimo 8 caracteres)*

### 6. Inicie o sistema

```bash
python app.py
```

Depois, abra no navegador o endereço exibido no terminal (por padrão, `http://127.0.0.1:5000`).

## Principais arquivos

- `app.py`: inicializa a aplicação Flask, registra os Blueprints (`auth`, `categorias` e `lancamentos`), cria as tabelas e gerencia o redirecionamento da rota raiz `/`.
- `database.py`: configura a conexão SQLite (`granaê.db`), a base declarativa (`DeclarativeBase`), a função `criando_banco()` e a sessão do SQLAlchemy.
- `seed.py`: script reproduzível e idempotente para criar e popular o banco com dados fictícios de demonstração.
- `requirements.txt`: lista das dependências Python com versões fixadas (`Flask`, `SQLAlchemy` e `Werkzeug`).
- `models/models.py`: definição das entidades relacionais `Usuario`, `Categoria` e `Lancamento` com chaves primárias, estrangeiras e relacionamentos 1:N.
- `controllers/auth/`: Blueprint, rotas e controle de cadastro, login e logout.
- `controllers/categorias/`: Blueprint e rotas de cadastro e listagem de categorias.
- `controllers/lancamentos/`: Blueprint e rotas de listagem, filtragem, cadastro, edição e exclusão de lançamentos.
- `utils/validacoes.py`: funções desacopladas para validação de texto, conversão de moeda brasileira, validação de data e cálculo do resumo financeiro.
- `static/css/style.css`: folha de estilos da aplicação com variáveis CSS para identidade visual, cards, tabela, alertas e modal.
- Templates Jinja2 (`base.html`, `categorias.html`, `financeiro.html`, `editar_lancamento.html` e templates de autenticação): estrutura visual com herança de template, mensagens `flash` e modal em JavaScript puro.

## Integrantes e Contribuições

| Integrante | Principais Contribuições (Código, Documentação e Testes) |
| :--- | :--- |
| **Eloá Costa de Araújo** | Elaboração da documentação de referência do projeto e participação na modelagem do banco de dados. |
| **Guilherme de Medeiros Dantas** | Criação e organização do dossiê técnico e execução dos testes do sistema. |
| **Jamily Gabrielle de Medeiros** | Modelagem do banco de dados, elaboração dos diagramas e participação na implementação do CRUD. |
| **João Victor Dantas e Souza** | Implementação de parte do CRUD, além da gravação e edição do vídeo de apresentação. |
| **Lucas Eduardo da Silva** | Implementação de parte do CRUD, roteirização do vídeo de apresentação e elaboração do `README.md`. |
| **Raissa Raquel da Silva Costa** | Colaboração na elaboração do `README.md` e no desenvolvimento do dossiê técnico. |

## Orientação

- **Orientador:** Prof. Dr. Ciro Medeiros
- **Coorientador:** Prof. Me. Joaildo Maia
- **Instituição:** IFRN — Campus Caicó | Técnico Integrado em Informática para Internet