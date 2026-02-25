📌 CRM API — Backend com Autenticação JWT

API RESTful desenvolvida em Python utilizando FastAPI, com autenticação baseada em JWT e arquitetura modular.

Este projeto simula o backend de um sistema de CRM (Customer Relationship Management), permitindo cadastro de usuários, autenticação segura e gerenciamento de clientes com rotas protegidas.

🎯 Objetivo do Projeto

O objetivo deste sistema é demonstrar:

Implementação de autenticação segura com JWT

Uso do fluxo OAuth2 Password

Estruturação profissional de projeto backend

Separação de responsabilidades (schemas, models, crud, routes)

Boas práticas de organização e versionamento

Este projeto foi desenvolvido com foco em portfólio técnico e aprendizado de arquitetura backend.

🏗️ Arquitetura

O sistema segue uma arquitetura modular organizada em camadas:

app/
├── main.py            
├── core/              
├── db/                
├── schemas/           
├── crud/              
├── api/routes/       

Separação de responsabilidades:

Models → Estrutura das tabelas no banco

Schemas → Validação e serialização de dados

CRUD → Operações de banco de dados

Routes → Definição das rotas HTTP

Core → Segurança e configuração

🔐 Autenticação

O sistema utiliza:

OAuth2 Password Flow

JWT (JSON Web Token)

Hash de senha com bcrypt

Fluxo de autenticação:

Usuário se registra

Usuário faz login

API gera um token JWT

O token é enviado automaticamente via Swagger (Authorize)

Rotas protegidas validam o token antes de permitir acesso

📦 Funcionalidades
👤 Usuário

Registro de novo usuário

Login com geração de token JWT

👥 Clientes

Criar cliente

Listar clientes

Rotas protegidas por autenticação

🛠 Tecnologias Utilizadas

Python 3.12

FastAPI

SQLAlchemy

SQLite

Pydantic

Passlib (bcrypt)

Uvicorn

▶ Como Executar o Projeto
1️⃣ Clone o repositório
git clone https://github.com/seuusuario/crm-api-fastapi.git
cd crm-api-fastapi
2️⃣ Crie um ambiente virtual

Linux / Mac:

python -m venv venv
source venv/bin/activate

Windows:

python -m venv venv
venv\Scripts\activate
3️⃣ Instale as dependências
pip install -r requirements.txt
4️⃣ Execute a aplicação
uvicorn app.main:app --reload
5️⃣ Acesse a documentação interativa
http://127.0.0.1:8000/docs

Use o botão Authorize para autenticar e testar as rotas protegidas.

🔎 Exemplos de Uso
Registrar usuário

POST /auth/register

{
  "email": "usuario@email.com",
  "password": "123456"
}
Login

POST /auth/login

Informe:

username (email)

password

O sistema retornará um token JWT.

📈 Melhorias Futuras

Associação de clientes ao usuário logado

Paginação e filtros

Dockerização

Testes automatizados com Pytest

Deploy em ambiente cloud

💡 O que este projeto demonstra

Conhecimento em desenvolvimento de APIs REST

Implementação de autenticação segura

Estruturação profissional de backend

Uso de padrões modernos de desenvolvimento Python
