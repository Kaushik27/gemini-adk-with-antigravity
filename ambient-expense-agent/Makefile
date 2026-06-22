# Makefile for ambient‑expense‑agent ADK project

.PHONY: install run test lint clean

install:
	uv sync  # install dependencies defined in pyproject.toml (uses uv)

run:
	uv run python -m agents_cli  # runs the ADK runtime (adjust if you have a specific entry point)

test:
	uv run pytest  # run any pytest suite

lint:
	uv run ruff check .

clean:
	rm -rf __pycache__ .venv .mypy_cache .ruff_cache
