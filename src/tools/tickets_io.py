import csv
from typing import List, Dict

def load_tickets_from_csv(path: str) -> List[Dict]:
    tickets = []
    with open(path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tickets.append({
                "id": row["id"],
                "customer_id": row.get("customer_id", ""),
                "subject": row.get("subject", ""),
                "body": row.get("body", ""),
                "created_at": row.get("created_at", ""),
                "priority": None,
                "category": None,
                "summary": None,
                "draft_reply": None,
                "final_reply": None,
            })
    return tickets

def save_tickets_to_csv(path: str, tickets: List[Dict]) -> None:
    if not tickets:
        return
    fieldnames = list(tickets[0].keys())
    with open(path, "w", newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tickets)
