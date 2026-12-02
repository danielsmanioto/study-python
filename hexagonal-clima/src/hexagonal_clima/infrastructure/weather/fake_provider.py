from __future__ import annotations

from hexagonal_clima.application.errors import WeatherProviderError
from hexagonal_clima.domain.models import Location, Temperature


class FakeWeatherProvider:
    DEFAULTS = {"são paulo": 22.0, "curitiba": 12.0, "moscou": -8.0}

    def __init__(self, temperatures: dict[str, float] | None = None) -> None:
        source = self.DEFAULTS if temperatures is None else temperatures
        self._temperatures = {k.lower(): v for k, v in source.items()}

    def current_temperature(self, location: Location) -> Temperature:
        try:
            return Temperature(self._temperatures[location.name.lower()])
        except KeyError as exc:
            raise WeatherProviderError(f"Sem dados fake para '{location.name}'.") from exc
