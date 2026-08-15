# 🏥 Sistema Hospitalar — Python + MySQL

Sistema hospitalar desenvolvido em Python com integração ao banco de dados MySQL.

Este projeto foi desenvolvido com o objetivo de praticar conceitos de programação em Python, banco de dados, operações CRUD, integração entre Python e MySQL, validações e organização de código em módulos.

---

## 📌 Funcionalidades

O sistema permite o gerenciamento de pacientes, médicos e consultas através de um menu interativo no terminal.

### 👤 Pacientes

- Cadastrar paciente
- Listar pacientes
- Atualizar informações do paciente
- Excluir paciente

### 👨‍⚕️ Médicos

- Cadastrar médico
- Listar médicos
- Atualizar informações do médico
- Excluir médico

### 📅 Consultas

- Cadastrar consulta
- Listar consultas
- Atualizar consulta
- Excluir consulta
- Validar a existência do paciente
- Validar a existência do médico
- Trabalhar com relacionamentos através de chaves estrangeiras

---

## 🚀 Tecnologias utilizadas

- **Python**
- **MySQL**
- **mysql-connector-python**
- **python-dotenv**
- **Git**
- **GitHub**

---

## 🗂️ Estrutura do projeto

```text
sistema-hospitalar-python-mysql/
│
├── componentes/
│   ├── __init__.py
│   ├── paciente.py
│   ├── medico.py
│   └── consulta.py
│
├── database.py
├── main.py
├── menu.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example

📄 Principais arquivos

main.py

Responsável por iniciar o sistema e apresentar o menu principal.

menu.py

Responsável pelos menus interativos e pela navegação entre pacientes, médicos e consultas, utilizando match case.

database.py

Responsável pela conexão entre a aplicação Python e o banco de dados MySQL.

paciente.py

Contém as operações CRUD relacionadas aos pacientes.

medico.py

Contém as operações CRUD relacionadas aos médicos.

consulta.py

Contém as operações CRUD relacionadas às consultas, incluindo validações relacionadas aos pacientes e médicos.

requirements.txt

Contém as dependências necessárias para executar o projeto.

.env.example

Arquivo de exemplo das variáveis de ambiente utilizadas para configurar a conexão com o banco de dados.

.gitignore

Define arquivos e pastas que não devem ser enviados para o GitHub, como o ambiente virtual e informações sensíveis.


---

### 🧠 O que estamos fazendo aqui?

Estamos mostrando que você **não simplesmente jogou todo o código em um arquivo**.

Você organizou:

```text
main.py
   ↓
menu.py
   ↓
componentes/
   ├── paciente.py
   ├── medico.py
   └── consulta.py
   ↓
database.py
   ↓
MySQL

---

## 🗄️ Banco de dados

O projeto utiliza o **MySQL** para armazenamento e gerenciamento dos dados.

As principais tabelas utilizadas são:

- `paciente`
- `medico`
- `consulta`

A tabela `consulta` possui relacionamentos com as tabelas `paciente` e `medico` através de chaves estrangeiras.

### 🔗 Relacionamentos

```text
paciente
   │
   │ id_paciente
   ↓
consulta
   ↑
   │ id_medico
   │
medico


### 🧠 Por que vale a pena colocar isso?

Porque alguém olhando seu projeto vai perceber que você sabe trabalhar com:

**Python → MySQL → relacionamentos → Foreign Keys → validações**

E isso é muito mais interessante para seu portfólio do que simplesmente escrever "fiz um CRUD".

---

## 📝 PASSO 5 — Segurança

Depois desse bloco, vamos explicar a parte do `.env` que acabamos de implementar.

Adicione:

```markdown
---

## 🔐 Configuração e segurança

As credenciais de acesso ao banco de dados são armazenadas em variáveis de ambiente através do arquivo `.env`.

Exemplo:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha
DB_DATABASE=sistema_hospital

---

## ▶️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/luizh-fgomes/sistema-hospitalar-python-mysql.git

2. Entre na pasta do projeto
cd sistema-hospitalar-python-mysql
3. Crie um ambiente virtual
python3 -m venv .venv
4. Ative o ambiente virtual

No macOS/Linux:

source .venv/bin/activate
5. Instale as dependências
pip install -r requirements.txt
6. Configure o banco de dados

Crie um banco de dados MySQL chamado:

sistema_hospital

Depois, crie um arquivo .env na raiz do projeto com suas credenciais:

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha
DB_DATABASE=sistema_hospital
7. Execute o sistema
python3 main.py

Após executar, o menu principal será exibido no terminal.

---


## 🧠 O que essa seção explica?

Basicamente:

```text
GitHub
   ↓
git clone
   ↓
cria .venv
   ↓
instala dependências
   ↓
configura MySQL
   ↓
cria .env
   ↓
python3 main.py
   ↓
🏥 Sistema Hospitalar

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, pude praticar e consolidar conhecimentos em:

- Python
- Funções e modularização
- Estruturas condicionais
- `match case`
- Operações CRUD
- SQL
- MySQL
- Integração entre Python e MySQL
- `mysql-connector-python`
- Chaves primárias e estrangeiras
- Integridade referencial
- Validação de dados
- Tratamento de exceções
- Variáveis de ambiente
- Organização de projetos
- Git e GitHub

Além da parte técnica, o projeto também me ajudou a desenvolver a capacidade de identificar e corrigir erros durante o desenvolvimento, principalmente relacionados à integração entre Python e MySQL.

---

## 👨‍💻 Autor

** Luiz Henrique de França Gomes **

Estudante de Análise e Desenvolvimento de Sistemas (FIAP), com interesse em programação, bancos de dados e análise de dados.

---

⭐ Projeto desenvolvido para fins de estudo e portfólio.