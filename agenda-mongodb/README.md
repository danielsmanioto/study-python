# 📒 Agenda de Contatos — MongoDB + Python CLI

Sistema de linha de comando para **cadastrar** e **consultar** contatos (nome + telefone) persistidos no MongoDB, com infraestrutura provida via Docker Compose.

---

## 🏗️ Arquitetura do Projeto

```
agenda-mongodb/
├── main.py            # CLI — menus e interação com o usuário
├── agenda.py          # CRUD — operações na coleção de contatos
├── database.py        # Conexão — gerencia o client do MongoDB
├── docker-compose.yml # Infra — MongoDB + Mongo Express (UI)
├── requirements.txt   # Dependências Python
├── .env               # Variáveis de ambiente (não versionado)
└── .env.example       # Template de variáveis
```

### Fluxo de Dados

```
main.py  ──(chama)──►  agenda.py  ──(usa)──►  database.py  ──►  MongoDB
 (CLI)                  (CRUD)                 (conexão)          (dados)
```

---

## 🚀 Como Executar

### Pré-requisitos

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) instalado e rodando
- Python 3.11+

---

### Passo 1 — Subir o MongoDB com Docker

```bash
cd agenda-mongodb
docker compose up -d
```

Isso sobe dois containers:

| Container | Porta | O que é |
|-----------|-------|---------|
| `agenda-mongodb` | `27017` | MongoDB |
| `agenda-mongo-express` | `8081` | Interface web do banco |

Acesse a UI do banco em: **http://localhost:8081**

Para verificar se estão rodando:

```bash
docker compose ps
```

---

### Passo 2 — Instalar Dependências Python

```bash
pip install -r requirements.txt
```

---

### Passo 3 — Configurar Variáveis de Ambiente

```bash
cp .env.example .env
```

> O `.env` já vem preenchido para o Docker local. Não precisa alterar nada para rodar localmente.

---

### Passo 4 — Executar a Agenda

```bash
python main.py
```

---

## 🖥️ Usando o Sistema

Ao iniciar, você verá o menu:

```
╔══════════════════════════════════════════╗
║       📒 AGENDA DE CONTATOS - MongoDB   ║
╚══════════════════════════════════════════╝

┌──────────────────────────────────────────┐
│  1  →  Cadastrar contato                 │
│  2  →  Consultar por nome                │
│  3  →  Listar todos                      │
│  4  →  Deletar contato                   │
│  0  →  Sair                              │
└──────────────────────────────────────────┘
```

### Opção 1 — Cadastrar

```
📝  CADASTRAR CONTATO
─────────────────────────────────────────────
  Nome:     João Silva
  Telefone: (11) 99999-8888

✅  Contato 'João Silva' cadastrado com sucesso!
```

### Opção 2 — Consultar por Nome

Busca parcial e **case-insensitive** (maiúsculas/minúsculas não importam).

```
🔍  CONSULTAR POR NOME
─────────────────────────────────────────────
  Nome (parcial): joão

🔍  2 contato(s) encontrado(s) para 'joão':

─────────────────────────────────────────────
  👤 Nome:     João Silva
  📞 Telefone: 11999998888
  🕐 Criado:   11/03/2026 14:30

  👤 Nome:     João Costa
  📞 Telefone: 21988887777
  🕐 Criado:   11/03/2026 15:00
```

### Opção 3 — Listar Todos

Exibe todos os contatos em ordem alfabética.

### Opção 4 — Deletar

Remove todos os registros com o nome exato informado.

---

## 🗄️ Estrutura no MongoDB

```
Banco:     agenda
Coleção:   contatos
Documento:
  {
    "_id":       ObjectId("..."),
    "nome":      "João Silva",
    "telefone":  "11999998888",
    "criado_em": ISODate("2026-03-11T14:30:00Z")
  }
```

O telefone é armazenado **apenas com dígitos** (ex: `11999998888`), independente do formato digitado.

---

## 🐳 Comandos Docker Úteis

```bash
# Subir os containers em background
docker compose up -d

# Ver status dos containers
docker compose ps

# Ver logs do MongoDB
docker compose logs -f mongodb

# Parar os containers (mantém os dados)
docker compose stop

# Parar E remover os containers
docker compose down

# Parar E remover containers + dados (CUIDADO!)
docker compose down -v
```

---

## 🔍 Acessar MongoDB pelo Terminal

```bash
# Entrar no shell do MongoDB dentro do container
docker exec -it agenda-mongodb mongosh -u admin -p admin123

# Dentro do mongosh:
use agenda
db.contatos.find().pretty()
db.contatos.countDocuments()
db.contatos.find({ nome: /joão/i })
```

---

## 🧪 Variáveis de Ambiente

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `MONGO_URI` | `mongodb://admin:admin123@localhost:27017/` | URI de conexão |
| `MONGO_DB` | `agenda` | Nome do banco de dados |
| `MONGO_COLLECTION` | `contatos` | Nome da coleção |

---

## 📚 Conceitos Aprendidos

- ✅ **PyMongo** — driver oficial do MongoDB para Python
- ✅ **Docker Compose** — orquestração de containers
- ✅ **Variáveis de ambiente** — com `python-dotenv`
- ✅ **CRUD no MongoDB** — insert, find, delete
- ✅ **Regex no MongoDB** — busca parcial case-insensitive (`$regex`)
- ✅ **Separação de responsabilidades** — database / CRUD / CLI em arquivos distintos
- ✅ **Tratamento de erros de conexão**
- ✅ **Type hints** e docstrings

---

## 💡 Ideias para Expandir

- [ ] Atualizar telefone de um contato existente
- [ ] Múltiplos telefones por contato
- [ ] Exportar agenda para CSV
- [ ] Importar contatos via CSV
- [ ] API REST com FastAPI
- [ ] Testes com `pytest` e `mongomock`

---

**Criado em:** 2026-03-11  
**Linguagem:** Python 3.11+ | **Banco:** MongoDB 7.0 | **Infra:** Docker Compose
