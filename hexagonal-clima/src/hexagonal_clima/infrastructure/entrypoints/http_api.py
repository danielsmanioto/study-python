from __future__ import annotations

from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from hexagonal_clima.application.errors import NoReadingFoundError, WeatherProviderError
from hexagonal_clima.application.ports.inbound import (
    FetchAndStoreTemperature,
    GetRecommendation,
    ListAlerts,
    ListReadings,
)
from hexagonal_clima.domain.errors import DomainError
from hexagonal_clima.domain.models import Reading


class ReadingIn(BaseModel):
    city: str


def _dump(r: Reading) -> dict[str, Any]:
    return {
        "city": r.location.name,
        "celsius": r.temperature.celsius,
        "observed_at": r.observed_at.isoformat(),
    }


def create_app(
    fetch: FetchAndStoreTemperature,
    recommend: GetRecommendation,
    history: ListReadings,
    alerts: ListAlerts,
) -> FastAPI:
    app = FastAPI(title="hexagonal-clima")

    @app.post("/readings", status_code=201)
    def post_reading(body: ReadingIn) -> dict[str, Any]:
        try:
            return _dump(fetch.fetch_and_store(body.city))
        except DomainError as exc:
            raise HTTPException(422, str(exc)) from exc
        except WeatherProviderError as exc:
            raise HTTPException(502, str(exc)) from exc

    @app.get("/recommendation")
    def get_recommendation(city: str) -> dict[str, str]:
        try:
            return {"recommendation": recommend.get_recommendation(city).value}
        except DomainError as exc:
            raise HTTPException(422, str(exc)) from exc
        except NoReadingFoundError as exc:
            raise HTTPException(404, str(exc)) from exc

    @app.get("/readings")
    def get_readings(city: str, limit: int = 10) -> list[dict[str, Any]]:
        try:
            return [_dump(r) for r in history.list_readings(city, limit)]
        except DomainError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.get("/alerts")
    def get_alerts(city: str, limit: int = 10) -> list[dict[str, Any]]:
        try:
            return [
                {
                    "city": a.location.name,
                    "celsius": a.temperature.celsius,
                    "raised_at": a.raised_at.isoformat(),
                }
                for a in alerts.list_alerts(city, limit)
            ]
        except DomainError as exc:
            raise HTTPException(422, str(exc)) from exc

    return app
