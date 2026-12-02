# P5 — Repository + Unit of Work

**Problema.** Ao gravar uma leitura de frio extremo também gravamos um alerta. Com dois repositórios independentes, uma falha entre os dois deixaria a leitura sem alerta (ou o contrário).

**Antes.** `ReadingRepository` injetado direto no serviço; cada operação confirmava sozinha.

**Depois.**
- Porta `UnitOfWork` com `readings`, `alerts`, `commit()` e protocolo de contexto. **Sem `commit()`, tudo é descartado** ao sair do `with` (rollback implícito, inclusive por exceção).
- `SQLiteUnitOfWork` usa uma conexão e uma transação reais; `InMemoryUnitOfWork` trabalha numa cópia e só publica no `commit()`.
- Repositórios SQLite não confirmam nada: a transação pertence à UoW.
- A chamada de rede ao provedor fica **fora** da transação.

**Custo.** O serviço sempre abre uma UoW, até para leituras. O `SQLiteDatabase` serializa as unidades com um lock, suficiente para estudo, mas não para alta concorrência.

**Quando não usar.** Quando só há um repositório e uma escrita por operação.

**Prova.** `tests/infrastructure/test_unit_of_work_contract.py`: a mesma suíte roda em memória e SQLite e cobre commit, rollback sem commit e rollback por exceção.
