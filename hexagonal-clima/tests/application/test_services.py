import pytest

from hexagonal_clima.application.errors import NoReadingFoundError, WeatherProviderError
from hexagonal_clima.domain.errors import InvalidLocationError
from hexagonal_clima.domain.recommendation import Recommendation
from tests.conftest import make_service


def test_fetch_and_store_returns_and_persists() -> None:
    svc = make_service({"Roma": 25})
    reading = svc.fetch_and_store("Roma")
    assert reading.temperature.celsius == 25
    assert svc.list_readings("Roma") == [reading]


def test_recommendation_uses_last_reading() -> None:
    temps = {"Roma": 25.0}
    svc = make_service(temps)
    svc.fetch_and_store("Roma")
    assert svc.get_recommendation("Roma") is Recommendation.GO_OUT


def test_recommendation_without_reading() -> None:
    with pytest.raises(NoReadingFoundError):
        make_service({}).get_recommendation("Roma")


def test_provider_failure_is_application_error_and_nothing_stored() -> None:
    svc = make_service({})
    with pytest.raises(WeatherProviderError):
        svc.fetch_and_store("Roma")
    assert svc.list_readings("Roma") == []


def test_blank_city_rejected() -> None:
    with pytest.raises(InvalidLocationError):
        make_service({}).fetch_and_store("  ")


def test_history_most_recent_first_with_limit() -> None:
    svc = make_service({"Roma": 10})
    for _ in range(3):
        svc.fetch_and_store("Roma")
    items = svc.list_readings("Roma", limit=2)
    assert len(items) == 2
    assert items[0].observed_at > items[1].observed_at


def test_strategy_swapped_without_touching_service() -> None:
    from hexagonal_clima.domain.recommendation import CallablePolicy

    svc = make_service({"Roma": 25}, policy=CallablePolicy(lambda t: Recommendation.STAY_HOME))
    svc.fetch_and_store("Roma")
    assert svc.get_recommendation("Roma") is Recommendation.STAY_HOME
