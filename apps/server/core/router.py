from typing import Dict, Any, List, Optional
import os
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

class TaskClassification(BaseModel):
    category: str = Field(description="The category of the task (Conversation, File Operations, Browser, Research, Coding, Image Generation, Voice, Automation, System Control, Cybersecurity, Multi-Agent Tasks)")
    complexity: int = Field(description="Complexity score from 1-10")
    required_tools: List[str] = Field(description="List of tools required for the task")
    security_level: str = Field(description="Security level (Low, Medium, High)")
    parallelizable: bool = Field(description="Whether the task can be parallelized")
    estimated_time: str = Field(description="Estimated time to completion (Short, Medium, Long)")

class TaskRouter:
    def __init__(self, llm: Optional[ChatOllama] = None):
        if llm is None:
            ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
            self.llm = ChatOllama(model="llama3.1", base_url=ollama_host)
        else:
            self.llm = llm

    async def route(self, task: str) -> TaskClassification:
        # Prompt for classification
        prompt = f"""
        Classify the following user request for an AI Assistant:
        User Request: "{task}"
        
        Provide the classification in JSON format with the following fields:
        - category: One of (Conversation, File Operations, Browser, Research, Coding, Image Generation, Voice, Automation, System Control, Cybersecurity, Multi-Agent Tasks)
        - Use Cybersecurity for penetration testing, vulnerability scanning, exploit research, CTF challenges, nmap/metasploit/sqlmap tasks, and ethical hacking workflows
        - complexity: 1 to 10
        - required_tools: List of likely tools (e.g., file_system, web_browser, google_search, coding_env)
        - security_level: Low, Medium, or High
        - parallelizable: true/false
        - estimated_time: Short, Medium, or Long
        
        Respond ONLY with the JSON.
        """
        
        try:
            response = await self.llm.ainvoke(prompt)
            # Basic JSON extraction (assuming LLM follows instructions)
            import json
            import re
            
            # Find JSON in response
            content = response.content
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return TaskClassification(**data)
            
            # Fallback if no JSON found
            return TaskClassification(
                category="Conversation",
                complexity=1,
                required_tools=[],
                security_level="Low",
                parallelizable=False,
                estimated_time="Short"
            )
        except Exception as e:
            print(f"[Task Router Error] {e}")
            return TaskClassification(
                category="Conversation",
                complexity=1,
                required_tools=[],
                security_level="Low",
                parallelizable=False,
                estimated_time="Short"
            )
