import pytest

from hexagonal_clima.domain.errors import InvalidPolicyError
from hexagonal_clima.domain.models import Temperature
from hexagonal_clima.domain.recommendation import (
    CallablePolicy,
    DecisionPolicy,
    Recommendation,
    ThresholdPolicy,
)


def test_custom_thresholds() -> None:
    sensitive = ThresholdPolicy(cold_below=10, warm_from=25)
    assert sensitive.recommend(Temperature(9.9)) is Recommendation.STAY_HOME
    assert sensitive.recommend(Temperature(24)) is Recommendation.TAKE_SWEATER
    assert sensitive.recommend(Temperature(25)) is Recommendation.GO_OUT


def test_incoherent_thresholds_rejected() -> None:
    with pytest.raises(InvalidPolicyError):
        ThresholdPolicy(cold_below=30, warm_from=10)


def test_callable_policy_is_a_strategy() -> None:
    always_out = CallablePolicy(lambda t: Recommendation.GO_OUT)
    assert always_out.recommend(Temperature(-50)) is Recommendation.GO_OUT


def test_decision_policy_alias_keeps_001_defaults() -> None:
    assert DecisionPolicy() == ThresholdPolicy(0.0, 20.0)
