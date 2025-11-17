import json
from typing import Dict, List
from src.agents.base_llm import LLMClient
from src.memory.session_service import InMemorySessionService
from src.memory.memory_bank import MemoryBank

TRIAGE_SYSTEM_PROMPT = """You are a customer support triage assistant.

Given a ticket, you must respond ONLY with a JSON object of the form:
{
  "priority": "P0" | "P1" | "P2" | "P3",
  "category": "Billing" | "Technical" | "Account" | "Other",
  "summary": "1-2 sentence summary"
}

Rules:
- P0 = critical outage, security, data loss, payment failure affecting many users.
- P1 = important issue affecting a single user or small group.
- P2 = standard request, minor bug.
- P3 = very low urgency, general question or feedback.

Do not add any extra keys, comments, or text outside the JSON.
"""


def _parse_json_response(raw: str) -> Dict:
    """
    Handle cases where the model wraps JSON in code fences, etc.
    """
    raw = raw.strip()
    # remove ```json ... ``` if present
    if raw.startswith("```"):
        raw = raw.strip("`")
        # drop first line (e.g., json)
        if "\n" in raw:
            raw = "\n".join(raw.splitlines()[1:])
    # try to extract JSON object
    start = raw.find("{")
    end = raw.rfind("}")
    if start != -1 and end != -1:
        raw = raw[start : end + 1]
    return json.loads(raw)


class TriageAgent:
    def __init__(
        self,
        llm: LLMClient,
        session_service: InMemorySessionService,
        memory_bank: MemoryBank,
    ):
        self.llm = llm
        self.session_service = session_service
        self.memory_bank = memory_bank

    def triage_ticket(self, ticket: Dict) -> Dict:
        prompt = f"""{TRIAGE_SYSTEM_PROMPT}

Ticket:
Subject: {ticket['subject']}
Body: {ticket['body']}
"""

        raw = self.llm.complete(prompt)
        try:
            result = _parse_json_response(raw)
        except Exception:
            # fallback if parsing fails
            result = {
                "priority": "P2",
                "category": "Other",
                "summary": ticket["subject"],
            }

        ticket.update(result)

        # store short memory for customer
        if ticket.get("customer_id"):
            self.memory_bank.add_customer_memory(
                ticket["customer_id"],
                f"{ticket['id']}: {ticket['summary']} "
                f"({ticket['category']}, {ticket['priority']})",
            )

        self.session_service.update(ticket["id"], triage=result)
        return ticket

    def triage_batch(self, tickets: List[Dict]) -> List[Dict]:
        return [self.triage_ticket(t) for t in tickets]
