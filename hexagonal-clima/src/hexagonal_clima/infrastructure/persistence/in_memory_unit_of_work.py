from __future__ import annotations

from dataclasses import dataclass, field
from types import TracebackType
from typing import Self

from hexagonal_clima.domain.models import Alert, Reading
from hexagonal_clima.infrastructure.persistence.in_memory_repository import (
    InMemoryAlertRepository,
    InMemoryReadingRepository,
)


@dataclass
class InMemoryStore:
    """Estado 'commitado'. Cada UoW trabalha numa cópia e só publica no commit."""

    readings: list[Reading] = field(default_factory=list)
    alerts: list[Alert] = field(default_factory=list)


class InMemoryUnitOfWork:
    def __init__(self, store: InMemoryStore) -> None:
        self._store = store
        self.readings = InMemoryReadingRepository()
        self.alerts = InMemoryAlertRepository()

    def __enter__(self) -> Self:
        self.readings = InMemoryReadingRepository(list(self._store.readings))
        self.alerts = InMemoryAlertRepository(list(self._store.alerts))
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        return None  # cópia de trabalho é descartada: rollback implícito

    def commit(self) -> None:
        self._store.readings[:] = self.readings.items
        self._store.alerts[:] = self.alerts.items
