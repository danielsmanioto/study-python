from __future__ import annotations

import sqlite3
from datetime import datetime

from hexagonal_clima.domain.models import Alert, Location, Reading, Temperature


class SQLiteReadingRepository:
    """Não faz commit: a transação pertence à Unit of Work."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn

    def add(self, reading: Reading) -> None:
        self._conn.execute(
            "INSERT INTO readings (location, celsius, observed_at) VALUES (?, ?, ?)",
            (reading.location.name, reading.temperature.celsius, reading.observed_at.isoformat()),
        )

    def last(self, location: Location) -> Reading | None:
        found = self.list(location, 1)
        return found[0] if found else None

    def list(self, location: Location, limit: int) -> list[Reading]:
        rows = self._conn.execute(
            "SELECT celsius, observed_at FROM readings WHERE location = ? "
            "ORDER BY observed_at DESC, id DESC LIMIT ?",
            (location.name, limit),
        ).fetchall()
        return [Reading(location, Temperature(c), datetime.fromisoformat(o)) for c, o in rows]


class SQLiteAlertRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn

    def add(self, alert: Alert) -> None:
        self._conn.execute(
            "INSERT INTO alerts (location, celsius, raised_at) VALUES (?, ?, ?)",
            (alert.location.name, alert.temperature.celsius, alert.raised_at.isoformat()),
        )

    def list(self, location: Location, limit: int) -> list[Alert]:
        rows = self._conn.execute(
            "SELECT celsius, raised_at FROM alerts WHERE location = ? "
            "ORDER BY raised_at DESC, id DESC LIMIT ?",
            (location.name, limit),
        ).fetchall()
        return [Alert(location, Temperature(c), datetime.fromisoformat(r)) for c, r in rows]
