class DomainError(Exception):
    """Base dos erros de regra de negócio."""


class InvalidLocationError(DomainError):
    """Localidade vazia ou inválida."""


class InvalidTemperatureError(DomainError):
    """Temperatura fora da faixa física plausível."""


class InvalidPolicyError(DomainError):
    """Limites de política incoerentes."""
