import argparse
from src.agents.ingestion_agent import IngestionAgent
from src.agents.triage_agent import TriageAgent
from src.agents.reply_agent import ReplyAgent
from src.agents.review_agent_gemini import ReviewAgentGemini
from src.agents.analytics_agents import AnalyticsAgent
from src.memory.session_service import InMemorySessionService
from src.memory.memory_bank import MemoryBank
from src.tools.tickets_io import save_tickets_to_csv

# NOTE: Replace this with actual Gemini/OpenAI later
from src.agents.base_llm import LLMClient  

def run_batch(tickets_path: str, kb_dir: str, output_path: str):
    print("→ Running ingestion...")
    ingestion = IngestionAgent()
    tickets, kb_docs = ingestion.ingest(tickets_path, kb_dir)

    session_service = InMemorySessionService()
    memory_bank = MemoryBank()

    # Placeholder LLMs — you will wire Gemini later for bonus points
    triage_llm = LLMClient("gemini-2.0-flash")
    reply_llm = LLMClient("gemini-2.0-flash")
    review_llm = LLMClient("gemini-2.0-flash")

    triage_agent = TriageAgent(triage_llm, session_service, memory_bank)
    reply_agent = ReplyAgent(reply_llm, kb_docs, session_service, memory_bank)
    review_agent = ReviewAgentGemini(review_llm, session_service)
    analytics_agent = AnalyticsAgent()

    print("→ Running triage...")
    tickets = triage_agent.triage_batch(tickets)

    print("→ Drafting replies...")
    tickets = reply_agent.draft_batch(tickets)

    print("→ Reviewing replies with Gemini...")
    tickets = [review_agent.review_reply(t) for t in tickets]

    print("→ Generating analytics...")
    stats = analytics_agent.summarize(tickets)
    print("Analytics:", stats)

    print(f"→ Saving output to {output_path}")
    save_tickets_to_csv(output_path, tickets)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tickets", type=str, default="data/sample_tickets.csv")
    parser.add_argument("--kb-dir", type=str, default="data/kb")
    parser.add_argument("--output", type=str, default="outputs/processed_tickets.csv")
    parser.add_argument("--mode", type=str, choices=["batch"], default="batch")
    args = parser.parse_args()

    if args.mode == "batch":
        run_batch(args.tickets, args.kb_dir, args.output)

if __name__ == "__main__":
    main()
