from __future__ import annotations

from hexagonal_clima.domain.models import Alert, Location, Reading


class InMemoryReadingRepository:
    def __init__(self, items: list[Reading] | None = None) -> None:
        self.items: list[Reading] = items if items is not None else []

    def add(self, reading: Reading) -> None:
        self.items.append(reading)

    def last(self, location: Location) -> Reading | None:
        found = self.list(location, 1)
        return found[0] if found else None

    def list(self, location: Location, limit: int) -> list[Reading]:
        mine = [r for r in self.items if r.location == location]
        return sorted(mine, key=lambda r: r.observed_at, reverse=True)[:limit]


class InMemoryAlertRepository:
    def __init__(self, items: list[Alert] | None = None) -> None:
        self.items: list[Alert] = items if items is not None else []

    def add(self, alert: Alert) -> None:
        self.items.append(alert)

    def list(self, location: Location, limit: int) -> list[Alert]:
        mine = [a for a in self.items if a.location == location]
        return sorted(mine, key=lambda a: a.raised_at, reverse=True)[:limit]
