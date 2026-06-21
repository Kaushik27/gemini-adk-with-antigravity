## Expense Approval Agent (ADK 2.0)

- **Input**: JSON event with the fields `amount`, `submitter`, `category`, `description`, `date`.
- **Rule 1**: If `amount` < $100 → auto‑approve instantly (no LLM involved).
- **Rule 2**: If `amount` >= $100 →
  1. Redact any PII (e.g., SSN) in the description.
  2. Call an LLM for risk analysis on the redacted data.
  3. Pause the workflow for a human reviewer to approve or reject.
- **Output**: JSON with `status` (`approved`, `pending_human`, `rejected`), optional `risk` and audit fields.
