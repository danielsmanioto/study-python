.PHONY: check test types arch run
check: test types arch
test:
	.venv/bin/pytest --cov=hexagonal_clima.domain --cov=hexagonal_clima.application --cov-fail-under=90 -q
types:
	.venv/bin/mypy
arch:
	.venv/bin/lint-imports
run:
	.venv/bin/python -m hexagonal_clima.main --city "São Paulo"
