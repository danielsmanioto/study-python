from datetime import UTC, datetime, timedelta

from hexagonal_clima.application.events import EventBus
from hexagonal_clima.application.handlers import store_cold_alert
from hexagonal_clima.application.services import WeatherService
from hexagonal_clima.domain.events import ExtremeColdDetected
from hexagonal_clima.domain.recommendation import RecommendationPolicy
from hexagonal_clima.infrastructure.persistence.in_memory_unit_of_work import (
    InMemoryStore,
    InMemoryUnitOfWork,
)
from hexagonal_clima.infrastructure.weather.fake_provider import FakeWeatherProvider


class FixedClock:
    """Relógio determinístico; cada chamada avança 1 minuto."""

    def __init__(self) -> None:
        self._t = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)

    def now(self) -> datetime:
        self._t += timedelta(minutes=1)
        return self._t


def make_service(
    temps: dict[str, float] | None = None,
    policy: RecommendationPolicy | None = None,
    bus: EventBus | None = None,
    store: InMemoryStore | None = None,
) -> WeatherService:
    store = store if store is not None else InMemoryStore()
    if bus is None:
        bus = EventBus()
        bus.subscribe(ExtremeColdDetected, store_cold_alert)
    return WeatherService(
        lambda: InMemoryUnitOfWork(store), FakeWeatherProvider(temps), FixedClock(), policy, bus
    )
