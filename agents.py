# agents.py – entry point for the ADK expense approval agent

"""Minimal ADK agent module.

The ADK runtime imports this module and expects a variable named `graph`
that implements a `process(event: Dict[str, Any]) -> Dict[str, Any]` method.
We simply import the graph implementation from `expense_workflow.py` and
expose it.
"""

from expense_workflow import ExpenseApprovalGraph

graph = ExpenseApprovalGraph()
