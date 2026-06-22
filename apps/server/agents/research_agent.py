from agents.base import BaseAgent
from typing import Any, List, Dict, Optional
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RESEARCH",
            description="Responsible for fetching information from the web, summarizing articles, and conducting open-ended research."
        )
        wrapper = DuckDuckGoSearchAPIWrapper(max_results=3)
        self.search_tool = DuckDuckGoSearchRun(api_wrapper=wrapper)

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Executes a web search based on the provided task or query.
        """
        print(f"[{self.name}] Initiating web research protocol for: {task}")
        
        try:
            # Performs the search
            raw_results = self.search_tool.invoke(task)
            
            # Record in history
            self.add_to_history("user", task)
            self.add_to_history("assistant", raw_results)
            
            return {
                "agent": self.name,
                "status": "success",
                "message": f"Research complete. Summary of findings:\n{raw_results}",
                "data": raw_results
            }
        except Exception as e:
            return {
                "agent": self.name,
                "status": "error",
                "message": f"Research protocol failed: {str(e)}"
            }
