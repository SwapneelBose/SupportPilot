from typing import Dict, Any

class InMemorySessionService:
    """
    Very simple session store keyed by session_id (e.g. ticket id).
    Stores arbitrary state (dict).
    """
    def __init__(self):
        self._sessions: Dict[str, Dict[str, Any]] = {}

    def get(self, session_id: str) -> Dict[str, Any]:
        return self._sessions.setdefault(session_id, {})

    def update(self, session_id: str, **kwargs):
        session = self.get(session_id)
        session.update(kwargs)
        self._sessions[session_id] = session
        return session
