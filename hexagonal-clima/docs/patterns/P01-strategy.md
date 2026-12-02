# P1 — Strategy

**Problema.** A regra "abaixo de 0 fica em casa, abaixo de 20 agasalho" estava fixa em `DecisionPolicy`. Quem sente mais frio, ou quem mora num clima diferente, precisaria de outra regra, e o caminho óbvio seria um `if` por perfil dentro do serviço.

**Antes.** Classe com limites embutidos; mudar a regra exigia editar o domínio.

**Depois.**
- `RecommendationPolicy` (`Protocol`) define só `recommend(Temperature)`.
- `ThresholdPolicy(cold_below, warm_from)` é a estratégia padrão, parametrizada e validada (`InvalidPolicyError`).
- `WeatherService` recebe a política por construtor e não conhece nenhuma implementação.
- `DecisionPolicy` continua existindo como alias (compatibilidade com o spec 001).

**Alternativa pythônica.** Em Python, a "estratégia" muitas vezes é só uma função. `CallablePolicy(fn)` adapta uma função à interface; para um caso simples, o `Protocol` já permite passar qualquer objeto com o método certo, sem herança.

**Custo.** Mais um conceito para ler. Com uma regra única e estável, a classe com limites fixos bastaria.

**Quando não usar.** Se só existe uma regra e nada indica que vá variar.

**Prova.** `tests/domain/test_policies.py` e `test_strategy_swapped_without_touching_service`.
