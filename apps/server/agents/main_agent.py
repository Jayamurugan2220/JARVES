from core.orchestrator import Orchestrator
from typing import Any, List, Dict, Optional
from agents.base import BaseAgent

class MainJarvisAgent(Orchestrator):
    def __init__(self):
        super().__init__()
        # Use the name the rest of the system expects
        self.name = "JARVIS"
        
    def register_agent(self, agent: BaseAgent):
        """
        Maintains compatibility with the existing registration pattern.
        """
        self.registry.register(agent)

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Override execute to set up the streaming callback if context provides a websocket.
        """
        # If we have a websocket in context, we could potentially hook up the streaming engine
        # However, since Orchestrator.execute manages its own flow, we just call it.
        return await super().execute(task, context)
