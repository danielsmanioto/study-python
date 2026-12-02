from __future__ import annotations

import argparse
from typing import TextIO

from hexagonal_clima.application.errors import ApplicationError
from hexagonal_clima.application.ports.inbound import (
    FetchAndStoreTemperature,
    GetRecommendation,
    ListAlerts,
    ListReadings,
)
from hexagonal_clima.domain.errors import DomainError

MESSAGES = {
    "STAY_HOME": "Não saia de casa.",
    "TAKE_SWEATER": "Leve um agasalho.",
    "GO_OUT": "Pode sair!",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="hexagonal_clima")
    parser.add_argument("--city", help="Cidade a consultar")
    parser.add_argument("--list", action="store_true", help="Lista o histórico da cidade")
    parser.add_argument("--alerts", action="store_true", help="Lista alertas de frio da cidade")
    parser.add_argument("--serve", action="store_true", help="Sobe a API HTTP")
    return parser


def run_cli(
    args: argparse.Namespace,
    fetch: FetchAndStoreTemperature,
    recommend: GetRecommendation,
    history: ListReadings,
    alerts: ListAlerts,
    out: TextIO,
) -> int:
    """Retorna o código de saída do processo."""
    if not args.city:
        print("Informe --city.", file=out)
        return 2
    try:
        if args.alerts:
            for a in alerts.list_alerts(args.city):
                print(f"{a.raised_at.isoformat()}  ALERTA {a.temperature.celsius:.1f} °C", file=out)
            return 0
        if args.list:
            for r in history.list_readings(args.city):
                print(f"{r.observed_at.isoformat()}  {r.temperature.celsius:.1f} °C", file=out)
            return 0
        reading = fetch.fetch_and_store(args.city)
        rec = recommend.get_recommendation(args.city)
    except (DomainError, ApplicationError) as exc:
        print(f"Erro: {exc}", file=out)
        return 1
    print(f"{reading.location.name}: {reading.temperature.celsius:.1f} °C — {MESSAGES[rec.value]}", file=out)
    return 0
