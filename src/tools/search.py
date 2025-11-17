from typing import List, Dict
import math

def simple_keyword_score(text: str, query: str) -> float:
    text = text.lower()
    query = query.lower()
    score = 0.0
    for word in query.split():
        if word in text:
            score += 1.0
    return score

def search_kb(docs: List[Dict], query: str, k: int = 3) -> List[Dict]:
    scored = []
    for doc in docs:
        score = simple_keyword_score(doc["content"], query)
        if score > 0:
            scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [doc for _, doc in scored[:k]]
