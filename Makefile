# Makefile for expense ADK project

.PHONY: install run test lint clean

install:
	uv sync  # install dependencies defined in pyproject.toml (uses uv)

run:
	uv run python agents.py  # or run the ADK runtime if applicable

lint:
	uv run ruff .

clean:
	rm -rf __pycache__ .venv
