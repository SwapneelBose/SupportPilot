from pathlib import Path
from typing import List, Dict

def load_kb_docs(kb_dir: str) -> List[Dict]:
    """Load all .md and .txt files under kb_dir as KB docs."""
    docs = []
    kb_path = Path(kb_dir)
    for path in kb_path.rglob("*"):
        if path.suffix.lower() in [".md", ".txt"]:
            text = path.read_text(encoding="utf-8")
            docs.append({
                "id": str(path),
                "title": path.stem,
                "content": text,
            })
    return docs
