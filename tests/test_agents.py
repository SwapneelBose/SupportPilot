from src.agents.ingestion_agent import IngestionAgent

def test_ingestion_loads_tickets_and_kb():
    agent = IngestionAgent()
    tickets, kb_docs = agent.ingest("data/sample_tickets.csv", "data/kb")
    assert len(tickets) > 0
    assert len(kb_docs) > 0
