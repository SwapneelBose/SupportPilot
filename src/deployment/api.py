from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

from src.agents.triage_agent import TriageAgent
from src.agents.reply_agent import ReplyAgent
from src.agents.review_agent_gemini import ReviewAgentGemini
from src.agents.base_llm import LLMClient
from src.memory.session_service import InMemorySessionService
from src.memory.memory_bank import MemoryBank
from src.tools.kb_io import load_kb_docs


app = FastAPI(
    title="SupportPilot API",
    description="Multi-agent customer support co-pilot powered by Gemini.",
    version="1.0"
)

# ---------- GLOBALS (for demo; in production you'd use dependency injection) ----------

session_service = InMemorySessionService()
memory_bank = MemoryBank()
kb_docs = load_kb_docs("data/kb")

triage_llm = LLMClient("gemini-2.0-flash")
reply_llm = LLMClient("gemini-2.0-flash")
review_llm = LLMClient("gemini-2.0-flash")

triage_agent = TriageAgent(triage_llm, session_service, memory_bank)
reply_agent = ReplyAgent(reply_llm, kb_docs, session_service, memory_bank)
review_agent = ReviewAgentGemini(review_llm, session_service)


# ---------- API Models ----------

class TicketIn(BaseModel):
    id: str
    customer_id: Optional[str] = ""
    subject: str
    body: str


# ---------- ENDPOINTS ----------

@app.post("/process_ticket")
def process_ticket(ticket: TicketIn):
    t = ticket.dict()

    # initialize fields
    t["priority"] = None
    t["category"] = None
    t["summary"] = None
    t["draft_reply"] = None
    t["final_reply"] = None

    # agent pipeline
    t = triage_agent.triage_ticket(t)
    t = reply_agent.draft_reply(t)
    t = review_agent.review_reply(t)

    return t


@app.get("/")
def home():
    return {"message": "SupportPilot API is running 🎉"}
