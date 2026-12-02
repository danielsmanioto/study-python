from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable
from typing import Any, TypeVar

from hexagonal_clima.application.ports.outbound import UnitOfWork

E = TypeVar("E")
Handler = Callable[[Any, UnitOfWork], None]


class EventBus:
    """Observer em memória. Handlers rodam dentro da transação do publicador."""

    def __init__(self) -> None:
        self._handlers: dict[type[Any], list[Handler]] = defaultdict(list)

    def subscribe(self, event_type: type[E], handler: Callable[[E, UnitOfWork], None]) -> None:
        self._handlers[event_type].append(handler)

    def publish(self, event: object, uow: UnitOfWork) -> None:
        for handler in self._handlers[type(event)]:
            handler(event, uow)
