from __future__ import annotations

from typing import Any, Protocol
from urllib.parse import quote

import requests

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.domain.errors import InvalidTemperatureError
from hexagonal_clima.domain.models import Location, Temperature


class HttpSession(Protocol):
    def get(self, url: str, timeout: float) -> Any: ...


class WttrInWeatherProvider:
    BASE_URL = "https://wttr.in"

    def __init__(self, session: HttpSession | None = None, timeout: float = 5.0) -> None:
        self._session: HttpSession = session or requests.Session()
        self._timeout = timeout

    def current_temperature(self, location: Location) -> Temperature:
        url = f"{self.BASE_URL}/{quote(location.name)}?format=j1"
        try:
            response = self._session.get(url, timeout=self._timeout)
            response.raise_for_status()
            celsius = float(response.json()["current_condition"][0]["temp_C"])
            return Temperature(celsius)
        except (requests.RequestException, KeyError, IndexError, ValueError, TypeError) as exc:
            raise WeatherProviderError(f"Falha ao consultar wttr.in: {type(exc).__name__}") from exc
        except InvalidTemperatureError as exc:
            raise WeatherProviderError(f"Provedor devolveu temperatura inválida: {exc}") from exc
