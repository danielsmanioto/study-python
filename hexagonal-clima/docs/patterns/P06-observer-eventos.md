# P6 — Observer / eventos de domínio

**Problema.** "Quando a leitura indica frio extremo, gerar alerta" não deve ser um `if` dentro de `fetch_and_store`: amanhã será e-mail, push, métricas, e o serviço viraria um acúmulo de efeitos colaterais.

**Depois.**
- `ExtremeColdDetected(reading)` é um fato do **domínio** (`domain/events.py`).
- `EventBus` (`application/events.py`) é um Observer simples: `subscribe(tipo, handler)` e `publish(evento, uow)`.
- Os handlers recebem **a UoW da transação em curso**. `store_cold_alert` grava o alerta na mesma transação da leitura (P5); `log_cold_alert` apenas registra.
- O serviço só sabe publicar o evento; quem assina é decidido em `main.py`.

**Consequência com o P5.** Se qualquer handler falhar, a leitura também é desfeita (`test_handler_failure_rolls_back_the_reading`).

**Custo.** Fluxo menos óbvio de ler: é preciso procurar os assinantes. Handlers síncronos e dentro da transação; efeitos externos lentos (e-mail) pediriam um mecanismo pós-commit ou fila.

**Quando não usar.** Quando há um único efeito e ele nunca vai mudar.

**Prova.** `tests/application/test_events_and_uow.py`.
