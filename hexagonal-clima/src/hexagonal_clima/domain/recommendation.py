from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from hexagonal_clima.domain.errors import InvalidPolicyError
from hexagonal_clima.domain.models import Temperature


class Recommendation(str, Enum):
    STAY_HOME = "STAY_HOME"
    TAKE_SWEATER = "TAKE_SWEATER"
    GO_OUT = "GO_OUT"


class RecommendationPolicy(Protocol):
    """Strategy: qualquer objeto com `recommend` serve."""

    def recommend(self, temperature: Temperature) -> Recommendation: ...


@dataclass(frozen=True)
class ThresholdPolicy:
    """< cold_below fica em casa; cold_below <= t < warm_from agasalho; >= warm_from pode sair."""

    cold_below: float = 0.0
    warm_from: float = 20.0

    def __post_init__(self) -> None:
        if self.cold_below > self.warm_from:
            raise InvalidPolicyError("cold_below não pode ser maior que warm_from.")

    def recommend(self, temperature: Temperature) -> Recommendation:
        if temperature.celsius < self.cold_below:
            return Recommendation.STAY_HOME
        if temperature.celsius < self.warm_from:
            return Recommendation.TAKE_SWEATER
        return Recommendation.GO_OUT


@dataclass(frozen=True)
class CallablePolicy:
    """Versão pythônica: uma função vira estratégia."""

    fn: Callable[[Temperature], Recommendation]

    def recommend(self, temperature: Temperature) -> Recommendation:
        return self.fn(temperature)


DecisionPolicy = ThresholdPolicy  # nome do spec 001, mantido por compatibilidade
