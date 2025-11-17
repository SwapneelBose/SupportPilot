from typing import List, Dict
from src.tools.metrics import compute_basic_metrics

class AnalyticsAgent:
    def __init__(self):
        pass

    def summarize(self, tickets: List[Dict]) -> Dict:
        stats = compute_basic_metrics(tickets)
        # Could also generate an LLM-written textual summary.
        return stats
