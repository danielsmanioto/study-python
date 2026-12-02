# P2 — Factory

**Problema.** `main.py` escolhia adapters com `if os.getenv(...)`. Cada novo adapter pedia mais um ramo e uma importação, e um valor inválido caía silenciosamente no `else`.

**Antes.** `if STORAGE == "memory": ... else: sqlite`.

**Depois.**
- `Settings.from_env()` lê e valida a configuração (dataclass imutável, testável com um dicionário).
- `STORAGE_BUILDERS` e `PROVIDER_BUILDERS` são tabelas nome → construtor. Adicionar um adapter é uma linha.
- `_pick` falha cedo com mensagem clara: `WEATHER_PROVIDER desconhecido: 'xyz'. Opções: [...]`.
- `build_service(settings)` monta tudo.

**Alternativa pythônica.** Dicionário de callables no lugar de uma hierarquia de factories. Python trata classes e funções como valores, então não precisa de `AbstractFactory`.

**Custo.** Indireção por nome (string). Erros de digitação só aparecem na execução, por isso a validação explícita.

**Quando não usar.** Com dois adapters fixos, o `if` simples é mais legível.

**Prova.** `tests/test_main_factory.py`.
