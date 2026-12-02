import pytest

from hexagonal_clima.application.events import EventBus
from hexagonal_clima.application.handlers import log_cold_alert, store_cold_alert
from hexagonal_clima.domain.events import ExtremeColdDetected
from hexagonal_clima.infrastructure.persistence.in_memory_unit_of_work import InMemoryStore
from tests.conftest import make_service


def test_cold_reading_raises_alert_in_same_transaction() -> None:
    svc = make_service({"Moscou": -8})
    svc.fetch_and_store("Moscou")
    assert len(svc.list_alerts("Moscou")) == 1


def test_mild_reading_raises_no_alert() -> None:
    svc = make_service({"Roma": 15})
    svc.fetch_and_store("Roma")
    assert svc.list_alerts("Roma") == []


def test_new_subscriber_needs_no_service_change() -> None:
    seen: list[str] = []
    bus = EventBus()
    bus.subscribe(ExtremeColdDetected, store_cold_alert)
    bus.subscribe(ExtremeColdDetected, lambda e, uow: seen.append(e.reading.location.name))
    make_service({"Moscou": -8}, bus=bus).fetch_and_store("Moscou")
    assert seen == ["Moscou"]


def test_handler_failure_rolls_back_the_reading() -> None:
    def broken(event: ExtremeColdDetected, uow: object) -> None:
        raise RuntimeError("falha no handler")

    bus = EventBus()
    bus.subscribe(ExtremeColdDetected, store_cold_alert)
    bus.subscribe(ExtremeColdDetected, broken)
    store = InMemoryStore()
    svc = make_service({"Moscou": -8}, bus=bus, store=store)
    with pytest.raises(RuntimeError):
        svc.fetch_and_store("Moscou")
    assert store.readings == [] and store.alerts == []


def test_log_handler_logs(caplog: pytest.LogCaptureFixture) -> None:
    bus = EventBus()
    bus.subscribe(ExtremeColdDetected, log_cold_alert)
    with caplog.at_level("WARNING"):
        make_service({"Moscou": -8}, bus=bus).fetch_and_store("Moscou")
    assert "Moscou" in caplog.text
