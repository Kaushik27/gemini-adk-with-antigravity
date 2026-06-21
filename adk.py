"""Minimal ADK entry‑point for the expense approval agent.

The ADK runtime expects a module named `adk` exposing a `graph`
instance that implements a `process` method. This file simply imports the
`ExpenseApprovalGraph` defined in `expense_workflow.py` and creates the
required instance.
"""

from expense_workflow import ExpenseApprovalGraph

graph = ExpenseApprovalGraph()
