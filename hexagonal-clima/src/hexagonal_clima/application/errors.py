class ApplicationError(Exception):
    """Base dos erros da camada de aplicação."""


class WeatherProviderError(ApplicationError):
    """O provedor de clima falhou ou respondeu algo inválido."""


class NoReadingFoundError(ApplicationError):
    """Não há leitura gravada para a localidade."""
