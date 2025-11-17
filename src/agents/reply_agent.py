from typing import Dict, List
from src.agents.base_llm import LLMClient
from src.tools.search import search_kb
from src.memory.session_service import InMemorySessionService
from src.memory.memory_bank import MemoryBank

REPLY_SYSTEM_PROMPT = """
You are a senior-level customer support specialist.

Your goal is to produce extremely helpful, complete, polite, and actionable replies.

STRICT REQUIREMENTS:
1. Start with a short, empathetic acknowledgement (1–2 lines).
2. Briefly explain WHY the issue might be happening (even if uncertain).
3. Provide 2–4 clear troubleshooting steps or actions the customer should take.
4. Add any relevant context from the knowledge base.
5. If information is missing, ask clear, specific clarifying questions.
6. Keep tone warm, human, and concise — no long paragraphs.
7. Do NOT invent sensitive data or account details.
8. End with a friendly invitation if they need more help.

ALWAYS prioritize helpfulness and completeness over brevity.

Reply only with the final customer-facing message.
"""



class ReplyAgent:
    def __init__(
        self,
        llm: LLMClient,
        kb_docs: List[Dict],
        session_service: InMemorySessionService,
        memory_bank: MemoryBank,
    ):
        self.llm = llm
        self.kb_docs = kb_docs
        self.session_service = session_service
        self.memory_bank = memory_bank

    def build_context(self, ticket: Dict) -> str:
        kb_hits = search_kb(self.kb_docs, ticket["body"] + " " + ticket["subject"])
        kb_text = "\n\n".join(
            f"### {d['title']}\n{d['content']}" for d in kb_hits
        ) or "(no relevant KB found)"

        memories = self.memory_bank.get_customer_memories(
            ticket.get("customer_id", "")
        )
        mem_text = "\n".join(memories) or "(no prior memories)"

        context = f"Top KB docs:\n{kb_text}\n\nCustomer memories:\n{mem_text}"
        return context

    def draft_reply(self, ticket: Dict) -> Dict:
        context = self.build_context(ticket)
        prompt = f"""{REPLY_SYSTEM_PROMPT}

Ticket:
Subject: {ticket['subject']}
Body: {ticket['body']}

Context:
{context}

Write your reply to the customer:
"""

        reply = self.llm.complete(prompt)

        ticket["draft_reply"] = reply
        self.session_service.update(ticket["id"], draft_reply=reply)
        return ticket

    def draft_batch(self, tickets: List[Dict]) -> List[Dict]:
        return [self.draft_reply(t) for t in tickets]
