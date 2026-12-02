# P3 — Adapter (o do GoF)

**Problema.** A Open-Meteo não devolve o mesmo formato do wttr.in: precisa de **duas chamadas** (geocoding da cidade e depois a previsão por latitude/longitude) e o campo da temperatura é outro.

**Distinção importante.** "Adapter" em Ports & Adapters é o papel de qualquer implementação de uma porta. O padrão GoF Adapter é mais específico: **traduzir uma interface incompatível para a esperada**. Aqui os dois coincidem.

**Depois.** `OpenMeteoWeatherProvider` implementa `WeatherProvider`, faz as duas chamadas, extrai `current.temperature_2m` e converte qualquer falha (rede, JSON inesperado, temperatura absurda) em `WeatherProviderError`. Nada de `requests` vaza para fora.

**Ganho.** Nenhum arquivo de `domain/` ou `application/` mudou. Só entrou o adapter e uma linha em `PROVIDER_BUILDERS`.

**Custo.** Duas chamadas de rede por consulta; o cache do P4 compensa.

**Prova.** `tests/infrastructure/test_open_meteo_and_decorators.py` (sessão HTTP falsa roteada por URL) e uma chamada real validada manualmente (`WEATHER_PROVIDER=openmeteo`).
