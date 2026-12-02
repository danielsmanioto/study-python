import io

import pytest

from hexagonal_clima.main import Settings, build_provider, build_service, main
from hexagonal_clima.infrastructure.clock import SystemClock
from hexagonal_clima.infrastructure.weather.decorators import LoggingWeatherProvider


def test_settings_from_env_defaults_and_overrides() -> None:
    assert Settings.from_env({}) == Settings()
    s = Settings.from_env({"STORAGE": "memory", "CACHE_TTL_SECONDS": "0", "RETRY_ATTEMPTS": "5"})
    assert (s.storage, s.cache_ttl_seconds, s.retry_attempts) == ("memory", 0, 5)


def test_unknown_names_fail_clearly() -> None:
    with pytest.raises(ValueError, match="WEATHER_PROVIDER desconhecido"):
        build_service(Settings(weather_provider="xyz", storage="memory"))
    with pytest.raises(ValueError, match="STORAGE desconhecido"):
        build_service(Settings(storage="xyz"))


def test_network_providers_are_decorated_and_fake_is_not() -> None:
    assert isinstance(build_provider(Settings(weather_provider="openmeteo"), SystemClock()), LoggingWeatherProvider)
    assert not isinstance(build_provider(Settings(weather_provider="fake"), SystemClock()), LoggingWeatherProvider)
    no_cache = build_provider(Settings(weather_provider="wttr", cache_ttl_seconds=0), SystemClock())
    assert isinstance(no_cache, LoggingWeatherProvider)


def test_wired_service_end_to_end_with_alert() -> None:
    svc = build_service(Settings(weather_provider="fake", storage="memory"))
    svc.fetch_and_store("Moscou")
    assert len(svc.list_alerts("Moscou")) == 1


def test_main_cli(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("WEATHER_PROVIDER", "fake")
    monkeypatch.setenv("STORAGE", "memory")
    assert main(["--city", "Curitiba"]) == 0
    assert "agasalho" in capsys.readouterr().out
