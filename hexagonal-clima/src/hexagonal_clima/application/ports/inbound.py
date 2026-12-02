from __future__ import annotations

from typing import Protocol

from hexagonal_clima.domain.models import Alert, Reading
from hexagonal_clima.domain.recommendation import Recommendation


class FetchAndStoreTemperature(Protocol):
    def fetch_and_store(self, location: str) -> Reading: ...


class GetRecommendation(Protocol):
    def get_recommendation(self, location: str) -> Recommendation: ...


class ListReadings(Protocol):
    def list_readings(self, location: str, limit: int = 10) -> list[Reading]: ...


class ListAlerts(Protocol):
    def list_alerts(self, location: str, limit: int = 10) -> list[Alert]: ...
