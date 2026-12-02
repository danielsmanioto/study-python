# Spec 002 — Especificação técnica (Design Patterns)

Detalha **como** o [PRD](./PRD.md) é executado sobre `hexagonal-clima/` (base do [spec 001](../001-projeto-hexagonal/spec.md)). Cada iteração mantém o comportamento externo e a regra de dependência.

## 1. Decisões fechadas (seção 8 do PRD)

| Pendência | Decisão |
|---|---|
| Mesma pasta ou cópia? | Mesma pasta `hexagonal-clima/` |
| Domínio | Clima mantido; P5/P6 introduzem **alertas de frio extremo** |
| Escopo desta execução | **P1 a P6** (critério de aceite do PRD). P7 a P10 ficam como backlog |

## 2. Iterações

| # | Padrão | Mudança | Arquivos principais | Teste que prova o ganho |
|---|---|---|---|---|
| P1 | Strategy | `RecommendationPolicy` (Protocol) + `ThresholdPolicy(cold_below, warm_from)` + `CallablePolicy`; `DecisionPolicy` vira alias | `domain/recommendation.py` | Serviço usa política de limites diferentes sem ser editado |
| P2 | Factory | `Settings.from_env()` + tabelas de construtores em `main.py`; nome desconhecido → erro claro | `main.py` | `build_service` por configuração, sem `if` encadeado |
| P3 | Adapter (GoF) | `OpenMeteoWeatherProvider` traduz geocoding + forecast para `Temperature` | `infrastructure/weather/open_meteo_provider.py` | Mesmo serviço, novo provedor, nenhuma linha de `application/` alterada |
| P4 | Decorator | `CachedWeatherProvider`, `RetryingWeatherProvider`, `LoggingWeatherProvider` sobre a porta | `infrastructure/weather/decorators.py` | Cache evita 2ª chamada; retry se recupera; provedor interno intocado |
| P5 | Repository + Unit of Work | Porta `UnitOfWork` agrupa `readings` e `alerts`; commit/rollback atômico | `application/ports/outbound.py`, `infrastructure/persistence/*unit_of_work.py` | Falha no meio não grava nada (memória e SQLite) |
| P6 | Observer / eventos de domínio | `ExtremeColdDetected` + `EventBus`; handler grava o alerta na mesma transação | `domain/events.py`, `application/events.py`, `application/handlers.py` | Novo assinante sem alterar `WeatherService`; falha do handler desfaz a leitura |

## 3. Contratos novos

| Item | Definição |
|---|---|
| `Alert` | `location`, `temperature`, `raised_at` (domínio, imutável) |
| `ExtremeColdDetected` | evento com `reading` |
| `AlertRepository` | `add(alert)`, `list(location, limit)` |
| `UnitOfWork` | `readings`, `alerts`, `__enter__`, `__exit__` (rollback implícito), `commit()` |
| `EventBus` | `subscribe(event_type, handler)`, `publish(event, uow)`; handler recebe `(event, uow)` |
| `ListAlerts` (porta de entrada) | `list_alerts(location, limit=10) -> list[Alert]` |
| HTTP | `GET /alerts?city=&limit=` |
| CLI | `--alerts` |

Regra do alerta: ao gravar uma leitura cuja recomendação seja `STAY_HOME`, publica-se `ExtremeColdDetected`.

## 4. Variáveis de ambiente (P2)

`WEATHER_PROVIDER`: `wttr` \| `openmeteo` \| `fake`. `STORAGE`: `sqlite` \| `memory`. `SQLITE_PATH`. `CACHE_TTL_SECONDS` (padrão 600; 0 desliga). `RETRY_ATTEMPTS` (padrão 3). Decoradores de cache, retry e log só se aplicam aos provedores de rede.

## 5. Invariantes (valem em todas as iterações)

- `pytest`, `mypy --strict` e `lint-imports` verdes.
- Cobertura >= 90% em `domain/` e `application/`.
- `domain/` e `application/` sem bibliotecas de I/O (`logging` da stdlib é permitido).
- Comportamento externo de CLI e HTTP preservado, exceto `--alerts` e `/alerts`.

## 6. Fora desta execução (backlog)

P7 Chain of Responsibility, P8 Template Method vs composição, P9 Singleton, P10 Null Object.

## 7. Status

| # | Status |
|---|---|
| P1–P6 | ✅ implementados, com doc em `hexagonal-clima/docs/patterns/` |
| P7–P10 | ⏳ backlog |
| Commits por iteração (RNF-03) | ⏳ ainda não feitos; as seis iterações estão no mesmo working tree |
