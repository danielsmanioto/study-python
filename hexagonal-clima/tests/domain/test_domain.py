import pytest

from hexagonal_clima.domain.errors import InvalidLocationError, InvalidTemperatureError
from hexagonal_clima.domain.models import Location, Temperature
from hexagonal_clima.domain.recommendation import DecisionPolicy, Recommendation


@pytest.mark.parametrize(
    ("celsius", "expected"),
    [
        (-0.1, Recommendation.STAY_HOME),
        (-30, Recommendation.STAY_HOME),
        (0, Recommendation.TAKE_SWEATER),
        (19.9, Recommendation.TAKE_SWEATER),
        (20, Recommendation.GO_OUT),
        (35, Recommendation.GO_OUT),
    ],
)
def test_policy_limits(celsius: float, expected: Recommendation) -> None:
    assert DecisionPolicy().recommend(Temperature(celsius)) is expected


@pytest.mark.parametrize("bad", ["", "   ", "\t"])
def test_blank_location_rejected(bad: str) -> None:
    with pytest.raises(InvalidLocationError):
        Location(bad)


def test_location_is_trimmed() -> None:
    assert Location("  Curitiba ").name == "Curitiba"


@pytest.mark.parametrize("bad", [-90.1, 60.1, 1000])
def test_temperature_out_of_range(bad: float) -> None:
    with pytest.raises(InvalidTemperatureError):
        Temperature(bad)


@pytest.mark.parametrize("ok", [-90, 60])
def test_temperature_bounds_accepted(ok: float) -> None:
    assert Temperature(ok).celsius == ok
