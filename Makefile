.DEFAULT_GOAL := help
.PHONY: help check preview render setup test coverage lint format format-check typecheck verify


help:
	@printf '%s\n' 'make check        - report installed tool versions' 'make preview      - start local Quarto preview' 'make render       - render site into docs/ and add .nojekyll' 'make setup        - synchronize Python environment' 'make test         - run pytest' 'make coverage     - run tests with coverage' 'make lint         - run Ruff lint checks' 'make format       - format Python files' 'make format-check - check Python formatting' 'make typecheck    - run Pyright' 'make verify       - run all non-mutating Python checks'

pre-check:
	quarto --version
	python3 --version
	uv --version

preview:
	quarto preview

render:
	quarto render

setup:
	uv sync --locked

test:
	uv run --locked pytest

coverage:
	uv run --locked pytest --cov=lowkey_studies --cov-report=term-missing

lint:
	uv run --locked ruff check src tests

format:
	uv run --locked ruff format src tests

format-check:
	uv run --locked ruff format --check src tests

typecheck:
	uv run --locked pyright

verify: test lint format-check typecheck

check: test lint format typecheck coverage

import-projects:
	uv run --locked lks import-projects $(if $(SOURCE),--source "$(SOURCE)")
