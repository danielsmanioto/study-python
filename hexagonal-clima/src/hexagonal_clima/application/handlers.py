from __future__ import annotations

import logging

from hexagonal_clima.application.ports.outbound import UnitOfWork
from hexagonal_clima.domain.events import ExtremeColdDetected
from hexagonal_clima.domain.models import Alert

logger = logging.getLogger(__name__)


def store_cold_alert(event: ExtremeColdDetected, uow: UnitOfWork) -> None:
    r = event.reading
    uow.alerts.add(Alert(r.location, r.temperature, r.observed_at))


def log_cold_alert(event: ExtremeColdDetected, uow: UnitOfWork) -> None:
    r = event.reading
    logger.warning("Frio extremo em %s: %.1f °C", r.location.name, r.temperature.celsius)
