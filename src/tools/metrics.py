from collections import Counter
from typing import List, Dict

def compute_basic_metrics(tickets: List[Dict]) -> Dict:
    priorities = Counter(t.get("priority") for t in tickets if t.get("priority"))
    categories = Counter(t.get("category") for t in tickets if t.get("category"))
    avg_reply_len = 0
    replies = [t.get("final_reply") or t.get("draft_reply") for t in tickets]
    replies = [r for r in replies if r]
    if replies:
        avg_reply_len = sum(len(r.split()) for r in replies) / len(replies)

    return {
        "ticket_count": len(tickets),
        "priority_counts": dict(priorities),
        "category_counts": dict(categories),
        "avg_reply_words": avg_reply_len,
    }
