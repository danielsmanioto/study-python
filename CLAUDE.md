# CLAUDE.md

Repositório de estudos de Python do Daniel (`study-python`). **Não é um projeto único**: cada pasta na raiz é um exemplo ou mini-projeto independente. Não há build, linter nem test runner globais. Veja `AGENTS.md` para as regras gerais de agentes; este arquivo cobre o que é específico do Claude Code.

## Como trabalhar aqui

- Entre na pasta do projeto antes de rodar qualquer coisa. Leia o `README.md` dela primeiro (existe em `agenda-mongodb`, `cadastra_dynamo`, `cadastro_mysql`, `lambda-login`, `api-*`, `pyspark_hello`, `classes`, etc.).
- Python 3.11+ (o ambiente local é 3.12). Dependências por projeto: `pip install -r requirements.txt` na pasta dele. **Não há `requirements.txt` na raiz.**
- Alguns arquivos de dependências têm nome errado (`requerements.txt`, `requerements.tx`). Não renomeie sem pedir; se renomear, atualize o README correspondente.
- Projetos com Docker (`agenda-mongodb`, `cadastra_dynamo`, `cadastro_mysql`) sobem com `docker compose up -d` dentro da pasta.
- Testes: só `lambda-login/test_lambda_function.py` é um teste real (`pytest lambda-login`). `tests/test.py` é um script de estudo, não uma suíte.
- Tabela de projetos e roadmap: `README.md` e `roteiro-de-estudos.md`.

## Specs (desenvolvimento guiado por especificação)

Os próximos projetos nascem em `specs/NNN-nome/`, com um `PRD.md` antes de qualquer código:

- `specs/001-projeto-hexagonal/` — aplicação Python em Arquitetura Hexagonal (Ports & Adapters).
- `specs/002-patterns-python/` — design patterns aplicados e evoluídos sobre a base do 001.

O `PRD.md` é a fonte de verdade. Se o código divergir dele, atualize o PRD na mesma mudança ou pergunte. Cada spec tem também um `spec.md` técnico (contratos, tarefas, status). O código vai em uma pasta própria na raiz, não dentro de `specs/`: os specs 001 e 002 vivem em `hexagonal-clima/` (veja o README dela; docs de cada padrão em `docs/patterns/`).

Comandos de `hexagonal-clima/` (usar o `.venv` da pasta): `.venv/bin/pytest`, `.venv/bin/mypy`, `.venv/bin/lint-imports`. O `make` pode não estar disponível no macOS sem as ferramentas da Apple; rode os comandos direto.

## Regras

- **Simplicidade de estudo**: priorize código claro e didático em vez de abstração de produção. Exceção: 001 e 002, onde a arquitetura é o objetivo.
- Hexagonal (001/002): `domain` não importa nada de `application` nem `infrastructure`; `application` só conhece `domain` e as portas; adapters implementam portas. A composição acontece só em `main.py` (composition root).
- Não commitar segredos. Use `.env` (ignorado) e atualize `.env.example` ao criar variáveis novas. Valores como `fakeSecretAccessKey` e `password` nos exemplos de Docker local são fictícios; não os replique em projetos novos.
- Não edite nada dentro de `venv/`, `*/venv/` ou `.idea/`. Estão versionados por engano (ver README, seção "Pendências").
- Documentação e comentários em português; identificadores de código novos em inglês nos specs 001/002.
- Commits e branches escopados a um projeto por vez. Só commite quando o Daniel pedir.
