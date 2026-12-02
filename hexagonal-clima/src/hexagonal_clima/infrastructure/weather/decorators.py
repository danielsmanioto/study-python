from __future__ import annotations

import logging
import time
from collections.abc import Callable
from datetime import datetime, timedelta

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.application.ports.outbound import Clock, WeatherProvider
from hexagonal_clima.domain.models import Location, Temperature

logger = logging.getLogger(__name__)


class CachedWeatherProvider:
    def __init__(self, inner: WeatherProvider, clock: Clock, ttl: timedelta) -> None:
        self._inner, self._clock, self._ttl = inner, clock, ttl
        self._cache: dict[str, tuple[datetime, Temperature]] = {}

    def current_temperature(self, location: Location) -> Temperature:
        key, now = location.name.lower(), self._clock.now()
        hit = self._cache.get(key)
        if hit and now - hit[0] < self._ttl:
            return hit[1]
        value = self._inner.current_temperature(location)
        self._cache[key] = (now, value)
        return value


class RetryingWeatherProvider:
    def __init__(
        self,
        inner: WeatherProvider,
        attempts: int = 3,
        delay: float = 0.5,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        if attempts < 1:
            raise ValueError("attempts deve ser >= 1")
        self._inner, self._attempts, self._delay, self._sleep = inner, attempts, delay, sleep

    def current_temperature(self, location: Location) -> Temperature:
        for attempt in range(1, self._attempts + 1):
            try:
                return self._inner.current_temperature(location)
            except WeatherProviderError:
                if attempt == self._attempts:
                    raise
                self._sleep(self._delay * attempt)
        raise AssertionError("inalcançável")  # pragma: no cover


class LoggingWeatherProvider:
    def __init__(self, inner: WeatherProvider) -> None:
        self._inner = inner

    def current_temperature(self, location: Location) -> Temperature:
        try:
            value = self._inner.current_temperature(location)
        except WeatherProviderError as exc:
            logger.warning("consulta falhou cidade=%s erro=%s", location.name, type(exc).__name__)
            raise
        logger.info("consulta ok cidade=%s celsius=%.1f", location.name, value.celsius)
        return value
