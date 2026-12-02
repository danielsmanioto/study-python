# P4 — Decorator

**Problema.** Queremos cache, retry e log nas consultas de clima sem alterar nenhum provedor e sem encher o serviço de preocupações de infraestrutura.

**Depois.** Três classes que **implementam a mesma porta e envolvem outra**: `CachedWeatherProvider` (TTL), `RetryingWeatherProvider` (tentativas com espera crescente) e `LoggingWeatherProvider`. Como o contrato é o mesmo, elas se empilham.

**Ordem em `build_provider`:** `Logging( Cache( Retry( provedor ) ) )`. O cache fica fora do retry, então um acerto de cache não gera rede nem retentativa. O log fica por fora para registrar também os acertos.

**Detalhes de projeto.**
- O relógio vem pela porta `Clock`, então o TTL é testável sem `sleep`.
- O `sleep` do retry é injetável (`sleep=`), então os testes não esperam.
- O log registra só cidade, temperatura e tipo do erro. Nunca o corpo da resposta.
- Só provedores de rede são decorados; o fake não, para os testes não esperarem retry.

**Alternativa pythônica.** `@decorator` em funções (`functools.lru_cache`). Aqui a classe é melhor: precisa de TTL, relógio injetado e implementa uma porta com estado.

**Custo.** Cache em memória do processo, sem invalidação além do TTL, e não compartilhado entre instâncias.

**Prova.** `test_cache_hits_then_expires`, `test_retry_recovers_and_backs_off`, `test_retry_gives_up`, `test_logging_decorator`.
