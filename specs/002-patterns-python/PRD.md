# PRD 002 — Design Patterns com Python

| Campo | Valor |
|---|---|
| Status | P1–P6 implementados. Detalhes em [`spec.md`](./spec.md) |
| Autor | Daniel Smanioto |
| Data | 2026-12-01 |
| Pasta do código | Evolução de `hexagonal-clima/` (decidir no fim do M1; ver seção 8) |
| Spec anterior | [`001-projeto-hexagonal`](../001-projeto-hexagonal/PRD.md) |

## 1. Contexto

O 001 entrega a base: uma aplicação hexagonal com portas e adapters. No 002 vamos **aplicar padrões de projeto de forma evolutiva** sobre essa base, resolvendo problemas reais que aparecem conforme o projeto cresce, em vez de "enfeitar" código com padrões sem motivo.

Em Python vários padrões clássicos (GoF) viram recursos da linguagem: funções de primeira classe, decorators, `Protocol`, `dataclass`, módulos como singleton. Parte do estudo é **saber quando o padrão em Python é muito mais simples que em Java**, e quando nem vale usar.

## 2. Objetivos

1. Introduzir cada padrão por um **problema concreto** do projeto, com o "antes" (código com dor) e o "depois".
2. Manter a regra de dependência hexagonal do 001 intacta a cada passo.
3. Registrar para cada padrão: problema, solução, alternativa pythônica, custo e quando não usar.
4. Manter testes verdes em todos os passos (refatoração segura).

## 3. Fora de escopo

- Cobrir os 23 padrões do GoF. Escolhemos os que têm motivo no projeto.
- Frameworks de DI, ORMs pesados ou microsserviços.

## 4. Catálogo de padrões e onde entram

Cada item é uma **iteração** pequena, com seu próprio commit e ADR curto.

| # | Padrão | Problema que resolve no projeto | Onde | Versão pythônica |
|---|---|---|---|---|
| P1 | **Strategy** | Regra de recomendação varia (limites por região, preferência do usuário) | `domain/` — `DecisionPolicy` | Funções/`Protocol`, sem hierarquia |
| P2 | **Factory** / **Abstract Factory** | `main.py` está crescendo com `if` para escolher adapters | `main.py` / `infrastructure/` | Função `build_app(config)` ou dicionário de construtores |
| P3 | **Adapter** (de verdade, o GoF) | Novo provedor de clima com formato de resposta diferente | `infrastructure/weather/` | Classe que traduz payload → `Reading` |
| P4 | **Decorator** | Cache, retry e log em volta do `WeatherProvider` sem mexer nele | `infrastructure/weather/` | Classe decoradora da porta + `functools` onde couber |
| P5 | **Repository** + **Unit of Work** | Gravar leitura e outro registro de forma atômica | `application/` + `persistence/` | Context manager (`with uow:`) |
| P6 | **Observer** / eventos de domínio | Notificar quando temperatura gera `STAY_HOME` | `domain/` + `application/` | Lista de handlers / bus simples em memória |
| P7 | **Chain of Responsibility** | Validações encadeadas da leitura antes de gravar | `application/` | Lista de callables |
| P8 | **Template Method** vs composição | Fluxo comum entre casos de uso | `application/` | Preferir composição; comparar e documentar |
| P9 | **Singleton** (e por que evitar) | Configuração e conexão compartilhadas | `main.py` | Módulo/instância única injetada, nunca global mutável |
| P10 | **Null Object** | Provedor/relatório opcional sem `if x is None` espalhado | `application/` | Implementação neutra da porta |

Ordem sugerida: P1 → P2 → P3 → P4 → P5 → P6, depois os demais conforme o interesse. Cada passo só começa com os testes do anterior verdes.

## 5. Requisitos

| ID | Requisito |
|---|---|
| RF-01 | Cada padrão tem uma entrada em `docs/patterns/PNN-nome.md` com: problema, antes/depois, alternativa pythônica, trade-offs. |
| RF-02 | O comportamento externo (CLI e HTTP) não muda entre iterações, salvo as funcionalidades novas explicitamente listadas. |
| RF-03 | Padrões de comportamento no domínio (P1, P6) não introduzem dependência de I/O. |
| RNF-01 | Regras do 001 mantidas: `mypy --strict`, teste de arquitetura, cobertura >= 90% em domain/application. |
| RNF-02 | Nenhum padrão entra sem um teste que demonstre o ganho (ex.: trocar a estratégia sem editar o serviço). |
| RNF-03 | Uma refatoração por commit; mensagem cita o padrão (`refactor(P4): cache decorator no WeatherProvider`). |

## 6. Fluxo de trabalho por iteração

1. Escrever o **teste/cenário que dói** (ex.: precisamos de um segundo provedor).
2. Mostrar a implementação ingênua e registrar a dor no doc do padrão.
3. Aplicar o padrão, deixando os testes antigos verdes.
4. Registrar custo e "quando não usar".
5. Atualizar este PRD (status da iteração) e o diagrama, se a estrutura mudou.

## 7. Critérios de aceite

- [ ] P1–P6 implementados, cada um com doc, testes e commit próprio.
- [ ] Para cada um, a alternativa pythônica está comparada com a versão "de livro".
- [ ] Teste de arquitetura do 001 continua passando.
- [ ] README do projeto lista os padrões aplicados com link para o doc de cada um.

## 8. Decisões pendentes

1. **Mesma pasta ou cópia?** Evoluir `hexagonal-clima/` mantém o histórico no git (uma tag `v1-hexagonal` marca o fim do 001). *Recomendação: mesma pasta + tag.*
2. **Domínio:** se o clima ficar pobre para P5/P6, ampliar com "alertas" e "favoritos" (localidades monitoradas) em vez de trocar de domínio.
3. Incluir um segundo exemplo fora do projeto (ex.: `design-patterns-arquiteturais`, no workspace `projets_senior`) como comparação? Não bloqueia.

## 9. Referências

- Erich Gamma et al., *Design Patterns* (GoF).
- Luciano Ramalho, *Fluent Python*, capítulo sobre padrões com funções de primeira classe.
- Harry Percival e Bob Gregory, *Architecture Patterns with Python* (Repository, Unit of Work, eventos de domínio).
- Brandon Rhodes, *Python Design Patterns*: https://python-patterns.guide/
- Seção 6 do [`roteiro-de-estudos.md`](../../roteiro-de-estudos.md).
