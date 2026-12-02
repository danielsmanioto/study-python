from datetime import timedelta
from typing import Any

import pytest
import requests

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.domain.models import Location, Temperature
from hexagonal_clima.infrastructure.weather.decorators import (
    CachedWeatherProvider,
    LoggingWeatherProvider,
    RetryingWeatherProvider,
)
from hexagonal_clima.infrastructure.weather.open_meteo_provider import OpenMeteoWeatherProvider
from tests.conftest import FixedClock
from tests.infrastructure.test_providers import FakeResponse

ROMA = Location("Roma")


class RoutedSession:
    def __init__(self, routes: dict[str, FakeResponse | Exception]) -> None:
        self.routes, self.urls = routes, []

    def get(self, url: str, timeout: float) -> Any:
        self.urls.append(url)
        for fragment, response in self.routes.items():
            if fragment in url:
                if isinstance(response, Exception):
                    raise response
                return response
        raise AssertionError(url)


GEO = FakeResponse({"results": [{"latitude": 41.9, "longitude": 12.5}]})
FORECAST = FakeResponse({"current": {"temperature_2m": 18.4}})


def test_open_meteo_translates_two_calls() -> None:
    session = RoutedSession({"geocoding": GEO, "forecast": FORECAST})
    assert OpenMeteoWeatherProvider(session).current_temperature(ROMA).celsius == 18.4
    assert "latitude=41.9&longitude=12.5" in session.urls[1]


@pytest.mark.parametrize(
    "routes",
    [
        {"geocoding": FakeResponse({}), "forecast": FORECAST},
        {"geocoding": GEO, "forecast": FakeResponse({"current": {}})},
        {"geocoding": requests.Timeout("t"), "forecast": FORECAST},
        {"geocoding": GEO, "forecast": FakeResponse({"current": {"temperature_2m": 999}})},
    ],
)
def test_open_meteo_failures(routes: dict[str, FakeResponse | Exception]) -> None:
    with pytest.raises(WeatherProviderError):
        OpenMeteoWeatherProvider(RoutedSession(routes)).current_temperature(ROMA)


class CountingProvider:
    def __init__(self, failures: int = 0) -> None:
        self.calls, self.failures = 0, failures

    def current_temperature(self, location: Location) -> Temperature:
        self.calls += 1
        if self.calls <= self.failures:
            raise WeatherProviderError("falhou")
        return Temperature(10)


def test_cache_hits_then_expires() -> None:
    inner = CountingProvider()
    clock = FixedClock()  # +1 min por chamada
    cached = CachedWeatherProvider(inner, clock, timedelta(minutes=5))
    cached.current_temperature(ROMA)
    cached.current_temperature(ROMA)
    assert inner.calls == 1
    for _ in range(6):
        clock.now()
    cached.current_temperature(ROMA)
    assert inner.calls == 2


def test_retry_recovers_and_backs_off() -> None:
    inner, sleeps = CountingProvider(failures=2), []
    RetryingWeatherProvider(inner, attempts=3, delay=1, sleep=sleeps.append).current_temperature(ROMA)
    assert inner.calls == 3 and sleeps == [1, 2]


def test_retry_gives_up() -> None:
    inner = CountingProvider(failures=9)
    with pytest.raises(WeatherProviderError):
        RetryingWeatherProvider(inner, attempts=2, sleep=lambda s: None).current_temperature(ROMA)
    assert inner.calls == 2


def test_retry_rejects_zero_attempts() -> None:
    with pytest.raises(ValueError):
        RetryingWeatherProvider(CountingProvider(), attempts=0)


def test_logging_decorator(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level("INFO"):
        LoggingWeatherProvider(CountingProvider()).current_temperature(ROMA)
        with pytest.raises(WeatherProviderError):
            LoggingWeatherProvider(CountingProvider(failures=1)).current_temperature(ROMA)
    assert "consulta ok cidade=Roma" in caplog.text and "consulta falhou" in caplog.text
