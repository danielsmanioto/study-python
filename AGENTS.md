# AGENTS.md

Guia para agentes de código (Claude Code, Codex, Copilot, etc.) neste repositório.

## Visão geral

`study-python` é um repositório de estudo: pastas independentes na raiz, cada uma com um exemplo ou mini-projeto Python. Não existe build, lint ou suíte de testes global. Proprietário: Daniel Smanioto.

## Setup

- Python 3.11+.
- Crie um ambiente virtual fora das pastas de projeto ou use o `.venv/` da raiz: `python -m venv .venv && source .venv/bin/activate`.
- Instale dependências por projeto: `cd <projeto> && pip install -r requirements.txt`.
- Variáveis de ambiente: copie `.env.example` para `.env` (nunca commitar).

## Comandos

| Objetivo | Comando |
|---|---|
| Rodar um script | `cd <projeto> && python arquivo.py` |
| Subir bancos locais | `cd <projeto> && docker compose up -d` (Mongo, DynamoDB local, MySQL) |
| Teste do Lambda | `pytest lambda-login` |
| Hexagonal (testes) | `cd hexagonal-clima && .venv/bin/pytest` |
| Hexagonal (tipos e arquitetura) | `cd hexagonal-clima && .venv/bin/mypy && .venv/bin/lint-imports` |
| Infra do Lambda | `cd lambda-login/terraform && terraform plan` |

Sempre leia o `README.md` do projeto antes de rodar; ele manda sobre comandos e portas.

## Estrutura

- Projetos práticos: `agenda-mongodb`, `cadastra_dynamo`, `cadastro_mysql`, `lambda-login`, `api-fastapi`, `api-flask`, `api-enderecos-viacep`, `web-calculadora`, `pyspark_hello`.
- Fundamentos (scripts soltos): `variables`, `datatypes`, `operators`, `if`, `loops`, `list`, `functions`, `classes`, `exceptions_pass_values`, `numbers`, `fluxos`, `venda`, `calculator`.
- Documentos: `roteiro-de-estudos.md` (roadmap Senior), `README.md`.
- **`hexagonal-clima/`**: implementação dos specs 001 e 002 (hexagonal + patterns P1–P6). Padrões documentados em `docs/patterns/`.
- **`specs/`**: PRD e `spec.md` de cada projeto (`001-projeto-hexagonal`, `002-patterns-python`). Leia o PRD antes de implementar qualquer coisa que ele cubra.

## Convenções

- PEP 8, type hints e docstrings curtas em código novo.
- Pastas e arquivos novos em `snake_case` ou `kebab-case`, seguindo o vizinho mais próximo.
- Em 001/002: dependências apontam para dentro (`infrastructure → application → domain`). O domínio não faz I/O. Dependências são injetadas por construtor no `main.py`.
- Testes novos com `pytest`. No domínio, sem mocks de I/O (ele não tem I/O). Na aplicação, use adapters em memória como fakes.

## Segurança

- Nunca commitar `.env`, chaves AWS, senhas ou `terraform.tfstate`.
- Os valores `fakeSecretAccessKey` / `password` em exemplos locais são fictícios; não os use em nada real.
- Não rode `terraform apply` nem comandos AWS contra conta real sem o Daniel pedir.

## Limites

- Não altere `venv/`, `*/venv/`, `.idea/` ou `__pycache__/`.
- Não reorganize ou renomeie projetos existentes sem pedido explícito; os READMEs apontam para esses caminhos.
- Mudanças ficam restritas ao projeto pedido. Não faça commit ou push sem pedido.

## Definição de pronto

Código roda conforme o README do projeto, testes relevantes passam, README/PRD atualizados se o comportamento mudou, nenhum segredo adicionado.
