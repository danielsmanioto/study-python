"""Contrato da Unit of Work, rodado contra memória e SQLite (P5)."""
from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import pytest

from hexagonal_clima.application.ports.outbound import UnitOfWorkFactory
from hexagonal_clima.domain.models import Alert, Location, Reading, Temperature
from hexagonal_clima.infrastructure.persistence.in_memory_unit_of_work import (
    InMemoryStore,
    InMemoryUnitOfWork,
)
from hexagonal_clima.infrastructure.persistence.sqlite_unit_of_work import SQLiteDatabase


def memory() -> UnitOfWorkFactory:
    store = InMemoryStore()
    return lambda: InMemoryUnitOfWork(store)


def sqlite() -> UnitOfWorkFactory:
    return SQLiteDatabase(":memory:").unit_of_work


FACTORIES: list[Callable[[], UnitOfWorkFactory]] = [memory, sqlite]
ROMA = Location("Roma")
BASE = datetime(2026, 1, 1, tzinfo=UTC)


def reading(celsius: float, minutes: int, city: str = "Roma") -> Reading:
    return Reading(Location(city), Temperature(celsius), BASE + timedelta(minutes=minutes))


@pytest.fixture(params=FACTORIES, ids=["memory", "sqlite"])
def uow_factory(request: pytest.FixtureRequest) -> UnitOfWorkFactory:
    return request.param()  # type: ignore[no-any-return]


def test_empty(uow_factory: UnitOfWorkFactory) -> None:
    with uow_factory() as uow:
        assert uow.readings.last(ROMA) is None
        assert uow.alerts.list(ROMA, 5) == []


def test_commit_persists_across_units(uow_factory: UnitOfWorkFactory) -> None:
    r = reading(21.5, 0)
    with uow_factory() as uow:
        uow.readings.add(r)
        uow.alerts.add(Alert(ROMA, r.temperature, r.observed_at))
        uow.commit()
    with uow_factory() as uow:
        assert uow.readings.last(ROMA) == r
        assert len(uow.alerts.list(ROMA, 5)) == 1


def test_without_commit_is_rolled_back(uow_factory: UnitOfWorkFactory) -> None:
    with uow_factory() as uow:
        uow.readings.add(reading(1, 0))
    with uow_factory() as uow:
        assert uow.readings.last(ROMA) is None


def test_exception_rolls_back_everything(uow_factory: UnitOfWorkFactory) -> None:
    with pytest.raises(RuntimeError), uow_factory() as uow:
        uow.readings.add(reading(1, 0))
        uow.alerts.add(Alert(ROMA, Temperature(1), BASE))
        raise RuntimeError("boom")
    with uow_factory() as uow:
        assert uow.readings.list(ROMA, 5) == [] and uow.alerts.list(ROMA, 5) == []


def test_order_limit_and_isolation(uow_factory: UnitOfWorkFactory) -> None:
    with uow_factory() as uow:
        for i in range(3):
            uow.readings.add(reading(float(i), i))
            uow.alerts.add(Alert(ROMA, Temperature(float(i)), BASE + timedelta(minutes=i)))
        uow.readings.add(reading(5, 10, "Paris"))
        uow.commit()
    with uow_factory() as uow:
        assert [x.temperature.celsius for x in uow.readings.list(ROMA, 2)] == [2.0, 1.0]
        assert [a.temperature.celsius for a in uow.alerts.list(ROMA, 2)] == [2.0, 1.0]
        assert uow.readings.last(Location("Paris")) is not None
