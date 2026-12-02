"""Composition root: único módulo que conhece todas as camadas."""
from __future__ import annotations

import os
import sys
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import timedelta
from typing import TypeVar

from hexagonal_clima.application.events import EventBus
from hexagonal_clima.application.handlers import log_cold_alert, store_cold_alert
from hexagonal_clima.application.ports.outbound import Clock, UnitOfWorkFactory, WeatherProvider
from hexagonal_clima.application.services import WeatherService
from hexagonal_clima.domain.events import ExtremeColdDetected
from hexagonal_clima.infrastructure.clock import SystemClock
from hexagonal_clima.infrastructure.entrypoints.cli import build_parser, run_cli
from hexagonal_clima.infrastructure.persistence.in_memory_unit_of_work import (
    InMemoryStore,
    InMemoryUnitOfWork,
)
from hexagonal_clima.infrastructure.persistence.sqlite_unit_of_work import SQLiteDatabase
from hexagonal_clima.infrastructure.weather.decorators import (
    CachedWeatherProvider,
    LoggingWeatherProvider,
    RetryingWeatherProvider,
)
from hexagonal_clima.infrastructure.weather.fake_provider import FakeWeatherProvider
from hexagonal_clima.infrastructure.weather.open_meteo_provider import OpenMeteoWeatherProvider
from hexagonal_clima.infrastructure.weather.wttr_in_provider import WttrInWeatherProvider


@dataclass(frozen=True)
class Settings:
    weather_provider: str = "wttr"
    storage: str = "sqlite"
    sqlite_path: str = "readings.db"
    cache_ttl_seconds: int = 600
    retry_attempts: int = 3

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> Settings:
        e = os.environ if env is None else env
        return cls(
            weather_provider=e.get("WEATHER_PROVIDER", "wttr"),
            storage=e.get("STORAGE", "sqlite"),
            sqlite_path=e.get("SQLITE_PATH", "readings.db"),
            cache_ttl_seconds=int(e.get("CACHE_TTL_SECONDS", "600")),
            retry_attempts=int(e.get("RETRY_ATTEMPTS", "3")),
        )


# Factory: tabelas de construtores em vez de if/elif encadeado.
STORAGE_BUILDERS: dict[str, Callable[[Settings], UnitOfWorkFactory]] = {
    "memory": lambda s: _memory_uow(),
    "sqlite": lambda s: SQLiteDatabase(s.sqlite_path).unit_of_work,
}
PROVIDER_BUILDERS: dict[str, Callable[[], WeatherProvider]] = {
    "wttr": WttrInWeatherProvider,
    "openmeteo": OpenMeteoWeatherProvider,
    "fake": FakeWeatherProvider,
}
NETWORK_PROVIDERS = {"wttr", "openmeteo"}


def _memory_uow() -> UnitOfWorkFactory:
    store = InMemoryStore()
    return lambda: InMemoryUnitOfWork(store)


T = TypeVar("T")


def _pick(table: Mapping[str, T], name: str, kind: str) -> T:
    try:
        return table[name]
    except KeyError:
        raise ValueError(f"{kind} desconhecido: '{name}'. Opções: {sorted(table)}") from None


def build_provider(settings: Settings, clock: Clock) -> WeatherProvider:
    provider = _pick(PROVIDER_BUILDERS, settings.weather_provider, "WEATHER_PROVIDER")()
    if settings.weather_provider not in NETWORK_PROVIDERS:
        return provider
    # Ordem: log (fora) -> cache -> retry -> provedor. Cache hit não gera retry nem rede.
    provider = RetryingWeatherProvider(provider, attempts=settings.retry_attempts)
    if settings.cache_ttl_seconds > 0:
        provider = CachedWeatherProvider(provider, clock, timedelta(seconds=settings.cache_ttl_seconds))
    return LoggingWeatherProvider(provider)


def build_service(settings: Settings | None = None) -> WeatherService:
    settings = settings or Settings.from_env()
    clock = SystemClock()
    uow_factory = _pick(STORAGE_BUILDERS, settings.storage, "STORAGE")(settings)
    bus = EventBus()
    bus.subscribe(ExtremeColdDetected, store_cold_alert)  # mesma transação da leitura
    bus.subscribe(ExtremeColdDetected, log_cold_alert)
    return WeatherService(uow_factory, build_provider(settings, clock), clock, bus=bus)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    service = build_service()
    if args.serve:
        import uvicorn

        from hexagonal_clima.infrastructure.entrypoints.http_api import create_app

        uvicorn.run(create_app(service, service, service, service))
        return 0
    return run_cli(args, service, service, service, service, sys.stdout)


if __name__ == "__main__":
    raise SystemExit(main())
