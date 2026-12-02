# hexagonal-clima

Aplicação de estudo em **Arquitetura Hexagonal (Ports & Adapters)** com **design patterns** aplicados de forma evolutiva. Consulta a temperatura de uma cidade, grava a leitura, recomenda o que vestir e gera alerta de frio extremo.

Specs: [`001`](../specs/001-projeto-hexagonal/PRD.md) (hexagonal) · [`002`](../specs/002-patterns-python/PRD.md) (patterns) · detalhes técnicos em cada `spec.md`.

## Rodar

```bash
cd hexagonal-clima
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

python -m hexagonal_clima.main --city "Curitiba"            # consulta, grava e recomenda
python -m hexagonal_clima.main --city "Curitiba" --list     # histórico
python -m hexagonal_clima.main --city "Moscou" --alerts     # alertas de frio
python -m hexagonal_clima.main --serve                      # API em http://127.0.0.1:8000/docs
```

Sem internet: `WEATHER_PROVIDER=fake STORAGE=memory python -m hexagonal_clima.main --city Moscou` (cidades fake: São Paulo, Curitiba, Moscou).

| Variável | Valores | Padrão |
|---|---|---|
| `WEATHER_PROVIDER` | `wttr` \| `openmeteo` \| `fake` | `wttr` |
| `STORAGE` | `sqlite` \| `memory` | `sqlite` |
| `SQLITE_PATH` | caminho do arquivo | `readings.db` |
| `CACHE_TTL_SECONDS` | segundos (0 desliga) | `600` |
| `RETRY_ATTEMPTS` | inteiro >= 1 | `3` |

API: `POST /readings {"city": "..."}`, `GET /recommendation?city=`, `GET /readings?city=&limit=`, `GET /alerts?city=&limit=`.

## Qualidade

```bash
.venv/bin/pytest --cov=hexagonal_clima.domain --cov=hexagonal_clima.application --cov-fail-under=90
.venv/bin/mypy            # strict em domain/ e application/
.venv/bin/lint-imports    # regra de dependência entre camadas
```

(O `Makefile` agrupa os três em `make check`.)

## Arquitetura

```
src/hexagonal_clima/
├── domain/          # regras puras: modelos, política, eventos (sem I/O)
├── application/     # portas, WeatherService, EventBus, handlers
├── infrastructure/  # adapters: SQLite/memória, wttr.in, Open-Meteo, decoradores, CLI, HTTP
└── main.py          # composition root (Settings + factories)
```

Dependências: `main → infrastructure → application → domain`, verificadas por `import-linter` e por teste.

## Padrões aplicados (spec 002)

| # | Padrão | Doc |
|---|---|---|
| P1 | Strategy | [docs/patterns/P01-strategy.md](docs/patterns/P01-strategy.md) |
| P2 | Factory | [docs/patterns/P02-factory.md](docs/patterns/P02-factory.md) |
| P3 | Adapter | [docs/patterns/P03-adapter.md](docs/patterns/P03-adapter.md) |
| P4 | Decorator | [docs/patterns/P04-decorator.md](docs/patterns/P04-decorator.md) |
| P5 | Repository + Unit of Work | [docs/patterns/P05-repository-unit-of-work.md](docs/patterns/P05-repository-unit-of-work.md) |
| P6 | Observer / eventos de domínio | [docs/patterns/P06-observer-eventos.md](docs/patterns/P06-observer-eventos.md) |

## Referência

Estrutura inspirada em [luizferreira-io/hexagonal-architecture-python-example](https://github.com/luizferreira-io/hexagonal-architecture-python-example) (GPL-3.0). O código aqui foi escrito do zero.
