.DEFAULT_GOAL := help

export QUARTO_PYTHON := $(CURDIR)/.venv/bin/python

.PHONY: help pre-check check preview render setup test coverage lint format format-check typecheck verify import-projects init-studies inspect-project

help:
	@printf '%s\n' 'make pre-check    - report installed tool versions' 'make check        - run tests, lint, formatting, type checking and coverage' 'make preview      - start local Quarto preview' 'make render       - render site into docs/' 'make setup        - synchronize Python environment' 'make test         - run pytest' 'make coverage     - run tests with coverage' 'make lint         - run Ruff lint checks' 'make format       - format Python files' 'make format-check - check Python formatting' 'make typecheck    - run Pyright' 'make verify       - run all non-mutating Python checks' 'make import-projects [SOURCE=path] - import selected XS projects' 'make init-studies - initialize missing study documents' 'make inspect-project SOURCE=path [LEVEL=summary] [FORMAT=text]'

pre-check:
	uv run --locked quarto --version
	uv run --locked python --version
	uv --version
	uv run --locked quarto check jupyter

preview:
	uv run --locked quarto preview

render:
	uv run --locked quarto render

setup:
	uv sync --locked

test:
	uv run --locked pytest -m "not slow"

coverage:
	uv run --locked pytest -m "not slow" --cov=lowkey_studies --cov=lowkey_xs --cov-report=term-missing

lint:
	uv run --locked ruff check src tests --fix

reformat:
	uv run --locked ruff format src tests

format-check:
	uv run --locked ruff format --check src tests

typecheck:
	uv run --locked pyright

verify: test lint format-check typecheck

check: test lint format typecheck coverage

import-projects:
	uv run --locked lks import-projects $(if $(SOURCE),--source "$(SOURCE)")

init-studies:
	uv run --locked lks init-studies

inspect-project:
	$(if $(strip $(SOURCE)),,$(error SOURCE must select an XS file))
	uv run --locked lks inspect-project "$(SOURCE)" --level "$(or $(LEVEL),summary)" --format "$(or $(FORMAT),text)"
