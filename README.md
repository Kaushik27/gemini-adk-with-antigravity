# Gemini ADK with Antigravity

Learning project for building agents with the [Google Agent Development Kit (ADK)](https://adk.dev/) as part of the Antigravity Gemini certification program.

## Repository Structure

```
gemini-adk-with-antigravity/
├── adk.py                    # ADK entry-point (exposes graph instance)
├── agents.py                 # Agent module entry-point
├── expense_workflow.py       # Expense approval graph (ADK 2.0)
├── pyproject.toml            # Root project dependencies
├── Makefile                  # Dev commands
├── specs/                    # Agent design specifications
│   └── expense-agent.md
└── ambient-expense-agent/    # Full ADK agent built with agents-cli
    ├── app/
    │   ├── agent.py          # Root agent with tools (weather, time, expense)
    │   └── app_utils/        # Telemetry and typing helpers
    ├── tests/                # Unit, integration, and eval tests
    ├── Dockerfile
    ├── pyproject.toml
    └── README.md
```

## Projects

### Expense Approval Workflow (root)

An ADK 2.0 graph-based workflow for processing expense reports.

**Business rules:**

| Amount | Action |
|--------|--------|
| < $100 | Auto-approved — no LLM involved |
| ≥ $100 | PII redacted → LLM risk analysis → pause for human review |

**Input event schema:**

```json
{
  "amount": 250.00,
  "submitter": "Jane Doe",
  "category": "Travel",
  "description": "Flight to NYC",
  "date": "2026-06-21"
}
```

**Output:**

```json
{ "status": "approved" | "pending_human" | "rejected", "risk": "low|medium|high", "event": {...} }
```

### ambient-expense-agent

A ReAct agent scaffolded with `agents-cli` v0.5.0, powered by Gemini Flash. Extends the expense approval logic with conversational tooling.

Built-in tools:
- `get_weather` — simulated weather lookup
- `get_current_time` — timezone-aware current time
- `handle_expense` — routes expense events through the approval rules

See [`ambient-expense-agent/README.md`](./ambient-expense-agent/README.md) for setup and deployment instructions.

## Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — package manager
- [agents-cli](https://github.com/google/agents-cli) — `uv tool install google-agents-cli`
- Google Cloud SDK with a configured project

## Quick Start

```bash
# Install root dependencies
uv sync

# Run lint
uv run ruff .

# Run tests
uv run pytest

# Start the ambient-expense-agent playground
cd ambient-expense-agent
agents-cli install
agents-cli playground
```

## Author

Kaushik Mandal
