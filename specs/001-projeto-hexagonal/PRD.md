# PRD 001 — Projeto Hexagonal em Python

| Campo | Valor |
|---|---|
| Status | Implementado (M1–M6). Detalhes em [`spec.md`](./spec.md) |
| Autor | Daniel Smanioto |
| Data | 2026-12-01 |
| Pasta do código | `hexagonal-clima/` (raiz do repositório) |
| Próximo spec | [`002-patterns-python`](../002-patterns-python/PRD.md) |

## 1. Contexto

Quero estudar e dominar a **Arquitetura Hexagonal (Ports & Adapters)**, proposta por Alistair Cockburn, construindo uma aplicação Python pequena, mas arquiteturalmente honesta. O objetivo não é o domínio de negócio; é praticar a separação entre regra de negócio, casos de uso e infraestrutura, e provar essa separação com testes e com a troca de adapters sem tocar no núcleo.

A referência principal é o exemplo didático [`luizferreira-io/hexagonal-architecture-python-example`](https://github.com/luizferreira-io/hexagonal-architecture-python-example) (licença **GPL-3.0**), que consulta a temperatura em uma API externa, grava em banco e devolve uma recomendação. Os livros e artigos que sustentam o desenho estão na seção 11.

> **Licença:** o exemplo é GPL-3.0. Aqui usamos só a **ideia e a estrutura de camadas**. O código será escrito do zero, sem copiar arquivos dele.

## 2. Problema

Em scripts de estudo (como os da raiz deste repositório), regra de negócio, I/O e framework ficam misturados. Isso impede testar a regra sem rede/banco e torna a troca de tecnologia cara. Quero um projeto de referência onde isso seja impossível por construção.

## 3. Objetivos

1. Entregar uma aplicação Python executável organizada em **domínio, aplicação e infraestrutura**, com a regra de dependência verificada automaticamente.
2. Ter **duas implementações** de cada porta de saída, para demonstrar a troca (ex.: SQLite ↔ memória; API real ↔ fake).
3. Ter **dois adapters de entrada** (CLI e HTTP/FastAPI) acionando o mesmo caso de uso.
4. Cobrir o domínio e a aplicação com testes **sem rede e sem disco**.
5. Servir de base para o spec 002 (design patterns).

## 4. Fora de escopo

- Autenticação, múltiplos usuários, deploy em nuvem, front-end.
- Persistência além de SQLite e memória.
- Event sourcing, CQRS e mensageria (podem entrar como evolução no 002).

## 5. Caso de uso proposto

Mesmo cenário do exemplo de referência, para permitir comparação lado a lado:

1. O usuário informa uma **localidade** (cidade).
2. O sistema consulta a **temperatura atual** em um provedor externo.
3. O sistema **grava** a leitura (localidade, temperatura °C, instante).
4. O sistema devolve uma **recomendação** com base na última leitura gravada.

### Regra de decisão (domínio)

A referência não define os limites exatos de 0 °C e 20 °C. Aqui fica explícito:

| Temperatura (°C) | Recomendação |
|---|---|
| `< 0` | `STAY_HOME` — não saia de casa |
| `0 <= t < 20` | `TAKE_SWEATER` — leve um agasalho |
| `>= 20` | `GO_OUT` — pode sair |

Temperatura fora de `[-90, 60]` é inválida e rejeitada pelo domínio (`InvalidTemperatureError`).

## 6. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF-01 | `FetchAndStoreTemperature(location)`: busca na API, valida, grava e retorna a leitura. |
| RF-02 | `GetRecommendation(location)`: lê a última leitura gravada e retorna a recomendação. Sem leitura, erro `NoReadingFoundError`. |
| RF-03 | `ListReadings(location, limit)`: retorna o histórico, mais recente primeiro. |
| RF-04 | Localidade vazia ou só com espaços é rejeitada no domínio (`InvalidLocationError`). |
| RF-05 | Falha do provedor vira `WeatherProviderError` (erro de aplicação), nunca exceção de `requests` vazando para fora do adapter. |

## 7. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF-01 | Python 3.11+, type hints em todo o código, `mypy --strict` limpo em `domain/` e `application/`. |
| RNF-02 | `domain/` e `application/` **não importam** `requests`, `sqlite3`, `fastapi` ou qualquer biblioteca de I/O. |
| RNF-03 | Regra de dependência verificada por teste (ex.: `import-linter` ou teste que varre imports). |
| RNF-04 | Cobertura de testes `>= 90%` em `domain/` e `application/`. |
| RNF-05 | Trocar adapter exige alterar **apenas** `main.py` (ou a config que ele lê). |
| RNF-06 | Nunca logar segredos; chaves do provedor vêm de variáveis de ambiente. |

## 8. Arquitetura

```
        Adapters de ENTRADA (driving)                 Adapters de SAÍDA (driven)
   ┌──────────────┐  ┌──────────────┐              ┌────────────────────────────┐
   │ CLI (argparse)│  │ HTTP FastAPI │              │ SQLiteReadingRepository     │
   └──────┬───────┘  └──────┬───────┘              │ InMemoryReadingRepository   │
          │                 │                       │ WttrInWeatherProvider       │
          ▼                 ▼                       │ FakeWeatherProvider         │
   ┌─────────────────────────────────┐             └──────────────▲─────────────┘
   │   Portas de ENTRADA (use cases)  │                            │ implementa
   │   ┌───────────────────────────┐ │             ┌──────────────┴─────────────┐
   │   │  APPLICATION               │ │  usa ────▶ │  Portas de SAÍDA (Protocol) │
   │   │  WeatherService            │ │             │  ReadingRepository          │
   │   │  ┌─────────────────────┐   │ │             │  WeatherProvider            │
   │   │  │ DOMAIN              │   │ │             └────────────────────────────┘
   │   │  │ Location, Reading,  │   │ │
   │   │  │ Recommendation,     │   │ │
   │   │  │ DecisionPolicy      │   │ │
   │   │  └─────────────────────┘   │ │
   │   └───────────────────────────┘ │
   └─────────────────────────────────┘
```

**Regra de dependência:** `infrastructure → application → domain`. Nunca o contrário.

### Estrutura de pastas proposta

```
hexagonal-clima/
├── src/hexagonal_clima/
│   ├── domain/
│   │   ├── models.py              # Location, Temperature, Reading (value objects / entidade)
│   │   ├── recommendation.py      # Recommendation (enum) + DecisionPolicy (regra pura)
│   │   └── errors.py              # InvalidLocationError, InvalidTemperatureError
│   ├── application/
│   │   ├── ports/
│   │   │   ├── inbound.py         # contratos dos casos de uso (driving)
│   │   │   └── outbound.py        # ReadingRepository, WeatherProvider (Protocol)
│   │   ├── services.py            # WeatherService: orquestra domínio + portas de saída
│   │   └── errors.py              # WeatherProviderError, NoReadingFoundError
│   ├── infrastructure/
│   │   ├── persistence/           # sqlite_repository.py, in_memory_repository.py
│   │   ├── weather/               # wttr_in_provider.py, fake_provider.py
│   │   └── entrypoints/           # cli.py, http_api.py (adapters de entrada)
│   └── main.py                    # composition root: escolhe adapters e injeta
├── tests/
│   ├── domain/                    # puro, sem fakes
│   ├── application/               # com adapters em memória / fake
│   ├── infrastructure/            # contrato de cada adapter (SQLite em :memory:, HTTP mockado)
│   └── architecture/              # teste da regra de dependência
├── pyproject.toml
├── .env.example
└── README.md
```

### Decisões de projeto

| Decisão | Escolha | Motivo |
|---|---|---|
| Portas | `typing.Protocol` | Tipagem estrutural, sem herança forçada nos adapters |
| Value objects | `@dataclass(frozen=True)` | Imutabilidade e validação no `__post_init__` |
| Injeção | Construtor, montada em `main.py` | Composition root único, sem container de DI |
| Tempo | Porta `Clock` ou parâmetro explícito | Testes determinísticos |
| Provedor | wttr.in (sem chave) como real; fake para testes | Evita depender de segredo para estudar |
| Testes de adapter | Mesma suíte de contrato rodando contra cada implementação | Prova que são intercambiáveis |

## 9. Plano de entrega

| Marco | Entrega | Critério de aceite |
|---|---|---|
| M1 | Domínio + testes | `DecisionPolicy` cobre os limites -0.1, 0, 19.9, 20; validações RF-04 |
| M2 | Application + portas + adapters em memória/fake | Casos de uso RF-01..03 passam com fakes, sem I/O |
| M3 | SQLite + wttr.in | Suíte de contrato verde para ambos os repositórios; provedor com HTTP mockado |
| M4 | CLI + `main.py` | `python -m hexagonal_clima.main --city "São Paulo"` imprime a recomendação |
| M5 | HTTP FastAPI | `POST /readings`, `GET /recommendation?city=`; mesmo serviço da CLI |
| M6 | Fitness da arquitetura | Teste de dependência + `mypy --strict` no CI local |

## 10. Critérios de aceite globais

- [ ] Trocar `SQLiteReadingRepository` por `InMemoryReadingRepository` altera só o `main.py`.
- [ ] `pytest tests/domain tests/application` roda sem rede e sem criar arquivos.
- [ ] Nenhum import de I/O em `domain/` ou `application/` (verificado por teste).
- [ ] README do projeto explica como rodar CLI, API e testes.
- [ ] Diagrama deste PRD reflete a estrutura real de pastas.

## 11. Referências

- Alistair Cockburn, *Hexagonal Architecture* (artigo original, 2005): https://alistair.cockburn.us/hexagonal-architecture/
- Tom Hombergs, *Get Your Hands Dirty on Clean Architecture* (Packt).
- Harry Percival e Bob Gregory, *Architecture Patterns with Python* ("Cosmic Python"): https://www.cosmicpython.com/
- Robert C. Martin, *Clean Architecture*.
- Exemplo de referência: https://github.com/luizferreira-io/hexagonal-architecture-python-example (GPL-3.0)

## 12. Questões em aberto

1. Domínio do clima mesmo, ou trocar por algo do meu dia a dia (ex.: contatos, bolão) para o 002 ter mais material? *Recomendação: manter o clima no 001 e decidir no 002.*
2. Usar `import-linter` (dependência extra) ou um teste próprio de imports? *Recomendação: `import-linter`, é a ferramenta que se usa em projeto real.*
3. Gerenciador de dependências: `pip` + `pyproject.toml` ou `uv`? *Recomendação: `uv`, se já estiver instalado.*
