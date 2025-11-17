from typing import Dict, List, Any
from collections import defaultdict

class MemoryBank:
    """
    Simple long-term memory:
    - per-customer memories
    - global memories (e.g. FAQs, macros)
    """
    def __init__(self):
        self.customer_memories: Dict[str, List[str]] = defaultdict(list)
        self.global_memories: List[str] = []

    def add_customer_memory(self, customer_id: str, text: str):
        self.customer_memories[customer_id].append(text)

    def get_customer_memories(self, customer_id: str) -> List[str]:
        return self.customer_memories.get(customer_id, [])

    def add_global_memory(self, text: str):
        self.global_memories.append(text)

    def get_global_memories(self) -> List[str]:
        return self.global_memories
