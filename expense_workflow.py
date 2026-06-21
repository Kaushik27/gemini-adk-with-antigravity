"""Expense approval workflow.

This module defines the ADK 2.0 graph workflow for processing expense
reports. The workflow logic is:

1. Receive a JSON event with the fields `amount`, `submitter`, `category`,
   `description`, and `date`.
2. If `amount` < 100 → auto‑approve (no LLM involved).
3. If `amount` >= 100 → invoke an LLM reviewer for risk analysis.
4. After the LLM step, pause the workflow awaiting a human decision.

The actual ADK graph nodes are defined in the `ExpenseApprovalGraph`
class below. The LLM call is abstracted via the `call_llm_risk_assessment`
helper – you can plug any Gemini/Vertex LLM endpoint here.
"""

from typing import Dict, Any
import re

# Placeholder for the ADK graph base class – in a real project this would be
# imported from the agents‑cli runtime.
try:
    from agents.graph import Graph
except ImportError:  # pragma: no cover
    class Graph:  # type: ignore
        pass


def call_llm_risk_assessment(event: Dict[str, Any]) -> str:
    """Call an LLM to perform risk analysis.

    This stub returns a dummy risk level. Replace the body with an actual
    Gemini/Vertex LLM call when the service is available.
    """
    # Example payload sent to the LLM – you can customise the prompt.
    prompt = (
        f"Assess the risk of the following expense report and return a short"
        f" risk rating (low, medium, high):\n{event}"
    )
    # TODO: integrate with Gemini LLM client.
    return "low"


def redact_pii(event: Dict[str, Any]) -> Dict[str, Any]:
    """Redact SSN patterns in the description field of the expense event.

    The function looks for patterns matching US Social Security Numbers
    (format XXX-XX-XXXX) and replaces them with a placeholder.
    """
    desc = event.get("description", "")
    # Simple SSN regex pattern
    redacted_desc = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[REDACTED SSN]", desc)
    # Return a shallow copy with the redacted description
    new_event = dict(event)
    new_event["description"] = redacted_desc
    return new_event


class ExpenseApprovalGraph(Graph):
    """ADK graph definition for expense approval.

    The `process` method is the entry point invoked by the ADK runtime. It
    receives the raw JSON event, applies the business rule, and returns a
    structured result that downstream nodes (LLM, human UI) can act upon.
    """

    def process(self, event: Dict[str, Any]) -> Dict[str, Any]:
        amount = float(event.get("amount", 0))
        # Auto‑approve for expenses strictly under $100.
        if amount < 100:
            # No LLM involved.
            return {
                "status": "approved",
                "reason": "auto",
                "event": event,
            }
        # For $100 or more we perform LLM risk analysis and then pause for human review.
        elif amount >= 100:
            # Redact any PII (e.g., SSN) before sending to the LLM
            sanitized_event = redact_pii(event)
            risk = call_llm_risk_assessment(sanitized_event)
            # Return the sanitized event for downstream human review
            return {
                "status": "pending_human",
                "risk": risk,
                "event": sanitized_event,
            }
