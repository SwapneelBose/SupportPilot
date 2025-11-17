from typing import Dict
from src.agents.base_llm import LLMClient
from src.memory.session_service import InMemorySessionService

REVIEW_PROMPT = """
You are an expert customer support quality reviewer.

Your goal is to transform the draft reply into the best possible version:
- maximize helpfulness
- ensure completeness
- ensure accuracy
- ensure polite, concise tone
- anticipate customer needs
- add missing steps or explanations
- remove any vague or generic statements
- ensure a structured, easy-to-read format

RULES:
1. Preserve correct information.
2. Fix unclear or incomplete sections.
3. Add troubleshooting steps if missing.
4. Ask clarifying questions ONLY if needed.
5. Maintain a warm & professional tone.
6. Always return ONLY the improved reply (no markdown, no explanations).

The improved reply must feel written by a senior support specialist.
"""



class ReviewAgentGemini:
    def __init__(self, gemini_llm: LLMClient, session_service: InMemorySessionService):
        self.llm = gemini_llm
        self.session_service = session_service

    def review_reply(self, ticket: Dict) -> Dict:
        draft = ticket.get("draft_reply") or ""
        prompt = f"""{REVIEW_PROMPT}

Customer ticket:
Subject: {ticket['subject']}
Body: {ticket['body']}

Draft reply:
{draft}
"""

        improved = self.llm.complete(prompt).strip()
        ticket["final_reply"] = improved
        self.session_service.update(ticket["id"], final_reply=improved)
        return ticket
