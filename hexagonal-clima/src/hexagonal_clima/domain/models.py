from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from hexagonal_clima.domain.errors import InvalidLocationError, InvalidTemperatureError

MIN_CELSIUS = -90.0
MAX_CELSIUS = 60.0


@dataclass(frozen=True)
class Location:
    name: str

    def __post_init__(self) -> None:
        cleaned = self.name.strip()
        if not cleaned:
            raise InvalidLocationError("A localidade não pode ser vazia.")
        object.__setattr__(self, "name", cleaned)


@dataclass(frozen=True)
class Temperature:
    celsius: float

    def __post_init__(self) -> None:
        if not MIN_CELSIUS <= self.celsius <= MAX_CELSIUS:
            raise InvalidTemperatureError(
                f"Temperatura {self.celsius} °C fora de [{MIN_CELSIUS}, {MAX_CELSIUS}]."
            )


@dataclass(frozen=True)
class Reading:
    location: Location
    temperature: Temperature
    observed_at: datetime


@dataclass(frozen=True)
class Alert:
    location: Location
    temperature: Temperature
    raised_at: datetime
