from typing import Any

import pytest
import requests

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.domain.models import Location
from hexagonal_clima.infrastructure.weather.fake_provider import FakeWeatherProvider
from hexagonal_clima.infrastructure.weather.wttr_in_provider import WttrInWeatherProvider


class FakeResponse:
    def __init__(self, payload: Any = None, status_error: bool = False) -> None:
        self._payload, self._err = payload, status_error

    def raise_for_status(self) -> None:
        if self._err:
            raise requests.HTTPError("500")

    def json(self) -> Any:
        return self._payload


class FakeSession:
    def __init__(self, response: FakeResponse | Exception) -> None:
        self.response, self.urls = response, []

    def get(self, url: str, timeout: float) -> Any:
        self.urls.append(url)
        if isinstance(self.response, Exception):
            raise self.response
        return self.response


def test_wttr_parses_temperature_and_encodes_city() -> None:
    session = FakeSession(FakeResponse({"current_condition": [{"temp_C": "18"}]}))
    temp = WttrInWeatherProvider(session).current_temperature(Location("São Paulo"))
    assert temp.celsius == 18.0
    assert "S%C3%A3o%20Paulo" in session.urls[0]


@pytest.mark.parametrize(
    "response",
    [
        requests.ConnectionError("down"),
        FakeResponse(status_error=True),
        FakeResponse({"unexpected": 1}),
        FakeResponse({"current_condition": [{"temp_C": "abc"}]}),
        FakeResponse({"current_condition": [{"temp_C": "999"}]}),
    ],
)
def test_wttr_failures_become_provider_error(response: FakeResponse | Exception) -> None:
    with pytest.raises(WeatherProviderError):
        WttrInWeatherProvider(FakeSession(response)).current_temperature(Location("X"))


def test_fake_provider_defaults_and_unknown() -> None:
    provider = FakeWeatherProvider()
    assert provider.current_temperature(Location("Moscou")).celsius == -8.0
    with pytest.raises(WeatherProviderError):
        provider.current_temperature(Location("Atlântida"))
