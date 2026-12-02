import io

from fastapi.testclient import TestClient

from hexagonal_clima.application.services import WeatherService
from hexagonal_clima.infrastructure.entrypoints.cli import build_parser, run_cli
from hexagonal_clima.infrastructure.entrypoints.http_api import create_app
from tests.conftest import make_service


def service() -> WeatherService:
    return make_service()


def cli(svc: WeatherService, *argv: str) -> tuple[int, str]:
    out = io.StringIO()
    code = run_cli(build_parser().parse_args(list(argv)), svc, svc, svc, svc, out)
    return code, out.getvalue()


def test_cli_happy_path_and_history() -> None:
    svc = service()
    code, text = cli(svc, "--city", "Curitiba")
    assert code == 0 and "agasalho" in text
    code, text = cli(svc, "--city", "Curitiba", "--list")
    assert code == 0 and "12.0" in text


def test_cli_errors() -> None:
    svc = service()
    assert cli(svc)[0] == 2
    code, text = cli(svc, "--city", "Atlântida")
    assert code == 1 and "Erro" in text
    assert cli(svc, "--city", "  ")[0] == 1


def test_http_flow() -> None:
    svc = service()
    client = TestClient(create_app(svc, svc, svc, svc))
    assert client.get("/recommendation", params={"city": "Moscou"}).status_code == 404
    created = client.post("/readings", json={"city": "Moscou"})
    assert created.status_code == 201 and created.json()["celsius"] == -8.0
    assert client.get("/recommendation", params={"city": "Moscou"}).json() == {
        "recommendation": "STAY_HOME"
    }
    assert len(client.get("/readings", params={"city": "Moscou"}).json()) == 1


def test_http_errors() -> None:
    svc = service()
    client = TestClient(create_app(svc, svc, svc, svc))
    assert client.post("/readings", json={"city": "Atlântida"}).status_code == 502
    assert client.post("/readings", json={"city": " "}).status_code == 422
    assert client.get("/recommendation", params={"city": " "}).status_code == 422
    assert client.get("/readings", params={"city": " "}).status_code == 422


def test_alerts_via_cli_and_http() -> None:
    svc = service()
    cli(svc, "--city", "Moscou")
    code, text = cli(svc, "--city", "Moscou", "--alerts")
    assert code == 0 and "ALERTA -8.0" in text
    client = TestClient(create_app(svc, svc, svc, svc))
    assert client.get("/alerts", params={"city": "Moscou"}).json()[0]["celsius"] == -8.0
    assert client.get("/alerts", params={"city": " "}).status_code == 422
