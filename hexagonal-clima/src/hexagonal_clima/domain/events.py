from dataclasses import dataclass

from hexagonal_clima.domain.models import Reading


@dataclass(frozen=True)
class ExtremeColdDetected:
    reading: Reading
