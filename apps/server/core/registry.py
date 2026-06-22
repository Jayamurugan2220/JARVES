from typing import Dict, Any, Type
from agents.base import BaseAgent

class AgentRegistry:
    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register(self, agent: BaseAgent):
        name = agent.name.upper()
        self._agents[name] = agent
        print(f"[Agent Registry] Registered agent: {name}")

    def get_agent(self, name: str) -> BaseAgent:
        return self._agents.get(name.upper())

    def list_agents(self) -> Dict[str, str]:
        return {name: agent.description for name, agent in self._agents.items()}

    def is_registered(self, name: str) -> bool:
        return name.upper() in self._agents
