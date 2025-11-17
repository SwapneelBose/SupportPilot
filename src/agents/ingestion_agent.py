from typing import List, Dict
from src.tools.tickets_io import load_tickets_from_csv
from src.tools.kb_io import load_kb_docs

class IngestionAgent:
    def __init__(self):
        self.tickets: List[Dict] = []
        self.kb_docs: List[Dict] = []

    def ingest(self, tickets_path: str, kb_dir: str):
        self.tickets = load_tickets_from_csv(tickets_path)
        self.kb_docs = load_kb_docs(kb_dir)
        return self.tickets, self.kb_docs
