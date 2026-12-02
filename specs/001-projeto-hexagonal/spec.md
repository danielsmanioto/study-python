# Spec 001 — Especificação técnica (Hexagonal)

Detalha **como** o [PRD](./PRD.md) é implementado em `hexagonal-clima/`. O PRD diz o quê e por quê; este documento fixa contratos, nomes e tarefas. Se o código divergir, atualize um dos dois na mesma mudança.

## 1. Contratos do domínio (`domain/`)

| Tipo | Definição | Regras |
|---|---|---|
| `Location` | `@dataclass(frozen)` com `name: str` | `strip()`; vazio → `InvalidLocationError` |
| `Temperature` | `@dataclass(frozen)` com `celsius: float` | fora de `[-90, 60]` → `InvalidTemperatureError` |
| `Reading` | `location`, `temperature`, `observed_at: datetime` | imutável |
| `Recommendation` | `Enum`: `STAY_HOME`, `TAKE_SWEATER`, `GO_OUT` | — |
| `DecisionPolicy.recommend(Temperature)` | função pura | `<0` STAY_HOME; `0<=t<20` TAKE_SWEATER; `>=20` GO_OUT |

## 2. Portas (`application/ports/`)

**Entrada** (`inbound.py`, `Protocol`):

| Porta | Assinatura |
|---|---|
| `FetchAndStoreTemperature` | `(location: str) -> Reading` |
| `GetRecommendation` | `(location: str) -> Recommendation` |
| `ListReadings` | `(location: str, limit: int = 10) -> list[Reading]` |

**Saída** (`outbound.py`, `Protocol`):

| Porta | Métodos |
|---|---|
| `ReadingRepository` | `add(reading)`, `last(location) -> Reading \| None`, `list(location, limit) -> list[Reading]` (mais recente primeiro) |
| `WeatherProvider` | `current_temperature(location) -> Temperature` (levanta `WeatherProviderError`) |
| `Clock` | `now() -> datetime` |

Erros de aplicação: `WeatherProviderError`, `NoReadingFoundError`.

## 3. Adapters

| Adapter | Porta | Notas |
|---|---|---|
| `InMemoryReadingRepository` | `ReadingRepository` | lista em memória |
| `SQLiteReadingRepository` | `ReadingRepository` | `sqlite3`, tabela `readings`, aceita `:memory:` |
| `WttrInWeatherProvider` | `WeatherProvider` | `GET https://wttr.in/{city}?format=j1`, campo `current_condition[0].temp_C`; `requests` fica só aqui; timeout 5 s |
| `FakeWeatherProvider` | `WeatherProvider` | dicionário cidade → °C |
| `SystemClock` | `Clock` | `datetime.now(UTC)` |
| CLI (`cli.py`) | usa as 3 portas de entrada | `--city`, `--list`, `--serve` |
| HTTP (`http_api.py`) | usa as 3 portas de entrada | FastAPI |

### HTTP

| Rota | Sucesso | Erros |
|---|---|---|
| `POST /readings` `{ "city": str }` | 201 + leitura | 422 inválido, 502 provedor |
| `GET /recommendation?city=` | 200 `{ "recommendation": ... }` | 404 sem leitura, 422 |
| `GET /readings?city=&limit=` | 200 lista | 422 |

## 4. Composição (`main.py`)

Variáveis de ambiente: `WEATHER_PROVIDER` (`wttr` \| `fake`, padrão `wttr`), `STORAGE` (`sqlite` \| `memory`, padrão `sqlite`), `SQLITE_PATH` (padrão `readings.db`). **É o único módulo que conhece todas as camadas.**

## 5. Estratégia de testes

| Camada | Como | Rede/disco |
|---|---|---|
| `domain` | puro, limites -0.1/0/19.9/20 e validações | não |
| `application` | `WeatherService` com repositório em memória, `FakeWeatherProvider` e relógio fixo | não |
| `infrastructure` | suíte de contrato parametrizada nos dois repositórios; wttr.in com sessão HTTP falsa; CLI e HTTP com `TestClient` | não (SQLite `:memory:`) |
| `architecture` | `import-linter` + teste de imports proibidos em `domain/` e `application/` | não |

## 6. Tarefas

| # | Tarefa | Marco | Status |
|---|---|---|---|
| T1 | Domínio e testes | M1 | ✅ |
| T2 | Portas, `WeatherService`, fakes e testes | M2 | ✅ |
| T3 | SQLite, wttr.in, contrato dos repositórios | M3 | ✅ |
| T4 | CLI e `main.py` | M4 | ✅ |
| T5 | HTTP FastAPI | M5 | ✅ |
| T6 | `import-linter`, `mypy --strict`, cobertura | M6 | ✅ |

## 7. Como validar

```bash
cd hexagonal-clima
uv venv && uv pip install -e ".[dev]"      # ou: python -m venv .venv && pip install -e ".[dev]"
make check      # ou rode pytest --cov, mypy e lint-imports direto (ver README do projeto)
```
