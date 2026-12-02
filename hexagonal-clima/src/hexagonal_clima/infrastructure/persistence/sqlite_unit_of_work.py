from __future__ import annotations

import sqlite3
import threading
from types import TracebackType
from typing import Self

from hexagonal_clima.infrastructure.persistence.sqlite_repository import (
    SQLiteAlertRepository,
    SQLiteReadingRepository,
)

SCHEMA = (
    "CREATE TABLE IF NOT EXISTS readings (id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "location TEXT NOT NULL, celsius REAL NOT NULL, observed_at TEXT NOT NULL)",
    "CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "location TEXT NOT NULL, celsius REAL NOT NULL, raised_at TEXT NOT NULL)",
)


class SQLiteDatabase:
    """Dona da conexão e do lock; uma UoW por vez (suficiente para estudo)."""

    def __init__(self, path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.lock = threading.RLock()
        with self.conn:
            for statement in SCHEMA:
                self.conn.execute(statement)

    def unit_of_work(self) -> SQLiteUnitOfWork:
        return SQLiteUnitOfWork(self)


class SQLiteUnitOfWork:
    def __init__(self, db: SQLiteDatabase) -> None:
        self._db = db
        self.readings = SQLiteReadingRepository(db.conn)
        self.alerts = SQLiteAlertRepository(db.conn)

    def __enter__(self) -> Self:
        self._db.lock.acquire()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        try:
            self._db.conn.rollback()  # no-op depois de commit()
        finally:
            self._db.lock.release()

    def commit(self) -> None:
        self._db.conn.commit()
