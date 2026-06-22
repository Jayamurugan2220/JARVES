from typing import List, Dict, Any, Optional
import datetime

class MemoryLayer:
    def __init__(self):
        self.short_term: List[Dict[str, Any]] = [] # Current conversation session
        self.long_term: List[Dict[str, Any]] = []  # Persistent knowledge (would use ChromaDB in real implementation)
        self.session_data: Dict[str, Any] = {}     # Session specific variables
        self.workflow_history: List[Dict[str, Any]] = [] # Patterns of successful workflows

    def add_short_term(self, role: str, content: str):
        self.short_term.append({
            "role": role,
            "content": content,
            "timestamp": datetime.datetime.now().isoformat()
        })
        # Keep short term memory concise (e.g., last 20 messages)
        if len(self.short_term) > 20:
            self.short_term.pop(0)

    def get_short_term(self) -> List[Dict[str, Any]]:
        return self.short_term

    def store_long_term(self, data: Dict[str, Any]):
        # This would interface with ChromaDB
        self.long_term.append(data)

    def set_session_variable(self, key: str, value: Any):
        self.session_data[key] = value

    def get_session_variable(self, key: str) -> Any:
        return self.session_data.get(key)

    def record_workflow_success(self, workflow_name: str, steps: List[str]):
        self.workflow_history.append({
            "name": workflow_name,
            "steps": steps,
            "timestamp": datetime.datetime.now().isoformat()
        })
