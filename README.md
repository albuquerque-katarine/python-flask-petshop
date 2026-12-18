# Python Flask Petshop

![Python Flask Petshop](./assets/banner.jpeg)

Aplicação web para gerenciamento de cadastros de clientes e seus animais de estimação, desenvolvida com Python, Flask e MySQL.

## Sobre o projeto

O Python Flask Petshop é uma aplicação CRUD (Create, Read, Update e Delete) que permite cadastrar, visualizar, editar e excluir informações de clientes e seus pets.

O projeto foi desenvolvido com o objetivo de praticar os fundamentos do desenvolvimento web utilizando Flask e integração com banco de dados MySQL.

## Funcionalidades

- Cadastro de clientes e pets.
- Listagem dos cadastros registrados.
- Edição das informações cadastradas.
- Exclusão de cadastros.
- Exibição do total de cadastros.
- Integração com banco de dados MySQL.
- Utilização de arquivo `.env` para armazenar as configurações de conexão.

## Tecnologias utilizadas

- Python
- Flask
- MySQL
- MySQL Connector
- Python Dotenv
- HTML5
- CSS3

## Estrutura do projeto

```text
python-flask-petshop/
│
├── .venv/
│
├── assets/
│   └── banner.png
│
├── templates/
│   ├── index.html
│   └── editar.html
│
├── static/
│   └── css/
│       └── style.css
│
├── app.py
├── database.py
├── .env
├── .gitignore
└── requirements.txt
```

## Banco de dados

O projeto utiliza o MySQL com um banco de dados chamado `petshop` e uma tabela chamada `cadastros`.

A tabela armazena as seguintes informações:

| Campo | Descrição |
|---|---|
| id | Identificador do cadastro |
| nome_cliente | Nome do cliente |
| telefone | Telefone do cliente |
| email | E-mail do cliente |
| nome_pet | Nome do animal |
| especie | Espécie do animal |
| raca | Raça do animal |
| idade | Idade do animal |

## Configuração do projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/albuquerque-katarine/python-flask-petshop.git
```

### 2. Entrar na pasta do projeto

```bash
cd python-flask-petshop
```

### 3. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar o ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Configurar o arquivo .env

Criar um arquivo `.env` na raiz do projeto:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=petshop
```

Substitua `sua_senha` pela senha configurada no seu MySQL.

### 7. Executar a aplicação

```bash
python app.py
```

A aplicação estará disponível em:

```text
http://127.0.0.1:5000
```

## Segurança

- As configurações de conexão com o banco de dados são armazenadas em um arquivo `.env`.
- O arquivo `.env` deve ser incluído no `.gitignore` para evitar a exposição de credenciais.
- As consultas SQL utilizam parâmetros para inserir e atualizar informações no banco de dados.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar:

- Desenvolvimento de aplicações web com Flask.
- Criação e organização de rotas.
- Utilização de métodos HTTP GET e POST.
- Integração entre Python e MySQL.
- Operações CRUD.
- Manipulação de formulários HTML.
- Utilização de templates com Jinja2.
- Organização de arquivos em um projeto Python.

## Projeto de portfólio

Projeto desenvolvido para fins de estudo e portfólio, com foco no aprendizado de Python, Flask e integração com banco de dados relacionais.

## Contatos

E-mail: [kba.2879@gmail.com](mailto:kba.2879@gmail.com)

Linkedin: [/katarine-albuquerque](https://www.linkedin.com/in/katarine-albuquerque/)
