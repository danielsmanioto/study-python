from __future__ import annotations

from datetime import datetime
from types import TracebackType
from typing import Protocol, Self

from hexagonal_clima.domain.models import Alert, Location, Reading, Temperature


class ReadingRepository(Protocol):
    def add(self, reading: Reading) -> None: ...

    def last(self, location: Location) -> Reading | None: ...

    def list(self, location: Location, limit: int) -> list[Reading]:
        """Mais recente primeiro."""
        ...


class AlertRepository(Protocol):
    def add(self, alert: Alert) -> None: ...

    def list(self, location: Location, limit: int) -> list[Alert]:
        """Mais recente primeiro."""
        ...


class WeatherProvider(Protocol):
    def current_temperature(self, location: Location) -> Temperature:
        """Levanta WeatherProviderError em falha."""
        ...


class Clock(Protocol):
    def now(self) -> datetime: ...


class UnitOfWork(Protocol):
    """Fronteira transacional: sem `commit()` explícito, tudo é descartado ao sair."""

    readings: ReadingRepository
    alerts: AlertRepository

    def __enter__(self) -> Self: ...

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None: ...

    def commit(self) -> None: ...


class UnitOfWorkFactory(Protocol):
    def __call__(self) -> UnitOfWork: ...
