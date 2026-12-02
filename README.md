# 🐍 Study Python

> Um repositório completo de exemplos práticos, scripts e projetos para aprender e dominar Python do básico ao avançado.

[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)](https://github.com/danielsmanioto/study-python)

---

## 📚 Sobre o Repositório

Este repositório é um guia prático de aprendizado em Python, contendo desde conceitos fundamentais até padrões avançados de desenvolvimento. Perfeito para iniciantes que desejam evoluir e desenvolvedores intermediários que buscam solidificar seus conhecimentos.

---

## 📂 Estrutura do Repositório

### 🎯 Projetos Principais

| Projeto | Descrição | Tags |
|---------|-----------|------|
| **[`agenda-mongodb`](./agenda-mongodb/README.md)** | CLI para cadastrar/consultar contatos no MongoDB | `MongoDB` `Docker` `CLI` `CRUD` |
| **[`cadastra_dynamo`](./cadastra_dynamo/README.md)** | Manipulação de tabelas AWS DynamoDB com Python | `AWS` `DynamoDB` `NoSQL` `Docker` |
| **[`cadastro_mysql`](./cadastro_mysql/README.md)** | Operações CRUD em MySQL com Python | `MySQL` `SQL` `Database` `Docker` |
| **[`lambda-login`](./lambda-login/README.md)** | Função AWS Lambda para autenticação com Terraform IaC | `AWS Lambda` `API Gateway` `Terraform` `Auth` |
| **[`api-fastapi`](./api-fastapi/README.md)** | API REST com FastAPI | `FastAPI` `REST API` `Async` |
| **[`api-flask`](./api-flask/README.md)** | API REST com Flask | `Flask` `REST API` `Web` |
| **[`api-enderecos-viacep`](./api-enderecos-viacep/README.md)** | Integração com API ViaCEP (CEP → Endereço) | `REST API` `Integration` `ViaCEP` |
| **[`web-calculadora`](./web-calculadora/README.md)** | Aplicação web de calculadora | `Web` `Frontend` `Backend` |

### 🧩 Módulos de Aprendizado

| Pasta | Tópico | Conteúdo |
|-------|--------|----------|
| `classes/` | OOP | Conceitos de classes e objetos |
| `exceptions_pass_values/` | Exceções | Tratamento de exceções |
| `functions/` | Funções | Definição e uso de funções |
| `loops/` | Controle de Fluxo | `for` e `while` |
| `list/` | Estruturas de Dados | Listas e manipulações |
| `numbers/` | Tipos Numéricos | Operações com números |
| `operators/` | Operadores | Operadores lógicos e aritméticos |
| `variables/` | Variáveis | Tipos e atribuições |
| `datatypes/` | Tipos de dados | Tipos built-in |
| `if/` e `fluxos/` | Controle de Fluxo | Condicionais e checagem de valores |
| `functions/` e `functions_forever/` | Funções | Definição, escopo e exemplos |
| `calculator/` e `venda/` | Exercícios | Calculadora e cálculo de venda |
| `hello/`, `first_app_pycharm/`, `script-pycharm/` | Primeiros passos | Hello world, app inicial e módulos da stdlib (`os`, `sys`, `json`, `datetime`, `random`, `math`) |
| `pyspark_hello/` | Big Data | Introdução ao PySpark |
| `roteiro-de-estudos.md` | 🎓 | **Roadmap completo para Senior Level** |

### 🏛️ Specs (próximos projetos)

Projetos novos nascem de um PRD em [`specs/`](./specs/) antes do código:

| Spec | Tema | Status |
|------|------|--------|
| **[`001-projeto-hexagonal`](./specs/001-projeto-hexagonal/PRD.md)** | Aplicação Python em Arquitetura Hexagonal (Ports & Adapters) → [`hexagonal-clima/`](./hexagonal-clima/README.md) | ✅ Implementado |
| **[`002-patterns-python`](./specs/002-patterns-python/PRD.md)** | Design patterns aplicados e evoluídos sobre o 001 (P1–P6) | ✅ P1–P6 · P7–P10 backlog |

---

## 🚀 Quick Start

### Pré-requisitos

- **Python 3.11+** instalado
- **Git** para clonar o repositório
- Para projetos específicos, veja os READMEs individuais

### Instalação

```bash
# Clone o repositório
git clone https://github.com/danielsmanioto/study-python.git
cd study-python

# (Opcional) Crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate

# Cada projeto tem suas próprias dependências (não há requirements.txt na raiz)
cd api-fastapi            # exemplo
pip install -r requirements.txt
```

> Alguns projetos usam o nome `requerements.txt` (com erro de grafia) ou não têm arquivo de dependências. Confira o README de cada pasta.

---

## 📝 Comandos Básicos Python

```bash
# Executar arquivo
python arquivo.py
python3 arquivo.py

# Abrir interpretador interativo
python
python3

# Sair do interpretador
quit()  # ou Ctrl+D

# Verificar versão
python --version
python3 --version

# Executar testes (hoje só existe teste real em lambda-login)
pytest lambda-login
```

---

## 🔒 Segurança

### ✅ Práticas Implementadas

- ✓ Credenciais **nunca** são commitadas (veja `.gitignore`)
- ✓ Variáveis de ambiente para dados sensíveis
- ✓ Arquivo `.env` listado em `.gitignore` (não versionado)
- ✓ Hashes para senhas de exemplo (demonstração apenas)

### 🛡️ Configuração de Variáveis de Ambiente

Para projetos que requerem AWS ou banco de dados:

```bash
# Crie um arquivo .env na raiz (não será versionado)
export AWS_REGION=us-east-1
export AWS_ACCESS_KEY_ID=your_key_here
export AWS_SECRET_ACCESS_KEY=your_secret_here
export DB_HOST=localhost
export DB_USER=admin
export DB_PASSWORD=your_password_here
```

Ou use um arquivo `.env`:
```
AWS_REGION=us-east-1
DB_HOST=localhost
```

**Acesse as variáveis em Python:**
```python
import os
from dotenv import load_dotenv

load_dotenv()
aws_region = os.getenv('AWS_REGION')
```

---

## 📖 Roadmap de Estudos

Consulte o arquivo **[`roteiro-de-estudos.md`](./roteiro-de-estudos.md)** para um roadmap completo com:

- 📌 Fundações sólidas (decorators, context managers, generators)
- 🎯 OOP avançada (herança, descriptors, metaclasses)
- ⚡ Concorrência (threading, async/await)
- 🧪 Testing e qualidade de código
- 🏗️ Design Patterns e arquitetura
- 📊 Performance e otimização
- 🌐 Web frameworks profissionais
- 🐳 Docker e CI/CD

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. **Fork** o repositório
2. Crie uma **branch** para sua feature (`git checkout -b feature/NovaFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add NovaFeature'`)
4. **Push** para a branch (`git push origin feature/NovaFeature`)
5. Abra um **Pull Request**

### Diretrizes

- Siga [PEP 8](https://www.python.org/dev/peps/pep-0008/) para estilo de código
- Adicione testes para novas funcionalidades
- Documente com docstrings claras
- Atualize o README se necessário

---

## 📋 Estrutura de Pastas

```
study-python/
├── 📁 cadastra_dynamo/       # DynamoDB examples
├── 📁 cadastro_mysql/         # MySQL examples
├── 📁 lambda-login/           # AWS Lambda + Terraform
├── 📁 api-fastapi/            # FastAPI REST API
├── 📁 api-flask/              # Flask REST API
├── 📁 web-calculadora/        # Web calculator app
├── 📁 classes/                # OOP examples
├── 📁 functions/              # Function examples
├── 📁 loops/                  # Flow control
├── 📁 pyspark_hello/          # PySpark intro
├── 📁 hexagonal-clima/        # Specs 001 + 002 implementados
├── 📁 specs/                  # PRDs: 001-projeto-hexagonal, 002-patterns-python
├── 📁 tests/                  # Scripts de estudo (ainda não é suíte pytest)
├── 📄 roteiro-de-estudos.md   # Complete Python study roadmap
├── 📄 CLAUDE.md / AGENTS.md   # Guia para agentes de código
├── 📄 README.md               # Este arquivo
├── 📄 .gitignore              # Git ignore file
└── 📄 .env.example            # Environment variables template
```

---

## 🎓 Tópicos Cobertos

> ✅ = há exemplo no repositório. Itens de nível intermediário e avançado marcados com 🗺️ estão no [`roteiro-de-estudos.md`](./roteiro-de-estudos.md) como teoria/roadmap, ainda sem projeto próprio.

### Básico
- ✅ Variáveis e tipos de dados
- ✅ Operadores
- ✅ Estruturas de controle (if/else, loops)
- ✅ Funções e escopo
- ✅ Listas, dicionários e sets

### Intermediário
- ✅ Programação Orientada a Objetos
- ✅ Exceções e tratamento de erros
- ✅ Módulos da biblioteca padrão (`script-pycharm/`)
- 🗺️ Compreensões (list, dict, set)
- 🗺️ Generators e iteradores
- 🗺️ Decorators

### Avançado
- 🗺️ Async/await e concorrência
- 🗺️ Descriptors e properties
- 🗺️ Context managers
- 🗺️ Metaclasses
- 🏛️ Arquitetura Hexagonal e Design patterns → specs [001](./specs/001-projeto-hexagonal/PRD.md) e [002](./specs/002-patterns-python/PRD.md)
- ✅ Testing (pytest em `lambda-login`)
- ✅ Web frameworks (FastAPI, Flask)
- ✅ AWS (Lambda, DynamoDB)
- ✅ Infrastructure as Code (Terraform)

---

## 📚 Recursos Recomendados

### Documentação
- [Python Official Docs](https://docs.python.org/3/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Real Python](https://realpython.com/)

### Livros
- "Fluent Python" - Luciano Ramalho
- "Effective Python" - Brett Slatkin
- "Clean Code" - Robert C. Martin

### Comunidades
- [Python Brasil](https://python.org.br/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/python)
- [r/learnprogramming](https://www.reddit.com/r/learnprogramming/)

---

## ⚠️ Pendências conhecidas

- As pastas `venv/` (raiz, `first_app_pycharm/`, `script-pycharm/`) e `.idea/` estão **versionadas** (~3,5 mil arquivos). Para remover do índice sem apagar do disco: `git rm -r --cached venv first_app_pycharm/venv script-pycharm/venv script-pycharm/.idea first_app_pycharm/.idea`.
- Não há arquivo `LICENSE`; defina a licença antes de divulgar o repositório.
- `tests/test.py` é um script de estudo, não uma suíte de testes.
- Os exemplos de Docker local usam credenciais fictícias (`password`, `fakeSecretAccessKey`); nunca reutilize em ambiente real.

---

## 👤 Autor

**Daniel Smanioto**

- 🌐 GitHub: [@danielsmanioto](https://github.com/danielsmanioto)

---

## ⭐ Se Este Repositório Foi Útil

Se este repositório ajudou você em sua jornada com Python, considere dar uma ⭐ **estrela**!

---

**Última atualização:** 2026-12-01 | **Versão:** 2.1
