from __future__ import annotations

from hexagonal_clima.application.errors import NoReadingFoundError
from hexagonal_clima.application.events import EventBus
from hexagonal_clima.application.ports.outbound import Clock, UnitOfWorkFactory, WeatherProvider
from hexagonal_clima.domain.events import ExtremeColdDetected
from hexagonal_clima.domain.models import Alert, Location, Reading
from hexagonal_clima.domain.recommendation import (
    Recommendation,
    RecommendationPolicy,
    ThresholdPolicy,
)


class WeatherService:
    """Implementa as portas de entrada orquestrando domínio, UoW e provedor."""

    def __init__(
        self,
        uow_factory: UnitOfWorkFactory,
        provider: WeatherProvider,
        clock: Clock,
        policy: RecommendationPolicy | None = None,
        bus: EventBus | None = None,
    ) -> None:
        self._uow_factory = uow_factory
        self._provider = provider
        self._clock = clock
        self._policy: RecommendationPolicy = policy or ThresholdPolicy()
        self._bus = bus or EventBus()

    def fetch_and_store(self, location: str) -> Reading:
        place = Location(location)
        temperature = self._provider.current_temperature(place)  # rede fica fora da transação
        reading = Reading(place, temperature, self._clock.now())
        with self._uow_factory() as uow:
            uow.readings.add(reading)
            if self._policy.recommend(temperature) is Recommendation.STAY_HOME:
                self._bus.publish(ExtremeColdDetected(reading), uow)
            uow.commit()
        return reading

    def get_recommendation(self, location: str) -> Recommendation:
        place = Location(location)
        with self._uow_factory() as uow:
            reading = uow.readings.last(place)
        if reading is None:
            raise NoReadingFoundError(f"Sem leitura gravada para '{place.name}'.")
        return self._policy.recommend(reading.temperature)

    def list_readings(self, location: str, limit: int = 10) -> list[Reading]:
        with self._uow_factory() as uow:
            return uow.readings.list(Location(location), limit)

    def list_alerts(self, location: str, limit: int = 10) -> list[Alert]:
        with self._uow_factory() as uow:
            return uow.alerts.list(Location(location), limit)
