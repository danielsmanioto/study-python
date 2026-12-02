from __future__ import annotations

from typing import Any
from urllib.parse import quote

import requests

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.domain.errors import InvalidTemperatureError
from hexagonal_clima.domain.models import Location, Temperature
from hexagonal_clima.infrastructure.weather.wttr_in_provider import HttpSession


class OpenMeteoWeatherProvider:
    """Adapter (GoF): traduz geocoding + forecast da Open-Meteo para a porta WeatherProvider."""

    GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
    FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    def __init__(self, session: HttpSession | None = None, timeout: float = 5.0) -> None:
        self._session: HttpSession = session or requests.Session()
        self._timeout = timeout

    def _get_json(self, url: str) -> Any:
        response = self._session.get(url, timeout=self._timeout)
        response.raise_for_status()
        return response.json()

    def current_temperature(self, location: Location) -> Temperature:
        try:
            geo = self._get_json(f"{self.GEO_URL}?name={quote(location.name)}&count=1")
            place = geo["results"][0]
            forecast = self._get_json(
                f"{self.FORECAST_URL}?latitude={place['latitude']}"
                f"&longitude={place['longitude']}&current=temperature_2m"
            )
            return Temperature(float(forecast["current"]["temperature_2m"]))
        except (requests.RequestException, KeyError, IndexError, ValueError, TypeError) as exc:
            raise WeatherProviderError(f"Falha ao consultar Open-Meteo: {type(exc).__name__}") from exc
        except InvalidTemperatureError as exc:
            raise WeatherProviderError(f"Provedor devolveu temperatura inválida: {exc}") from exc
