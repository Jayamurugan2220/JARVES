from agents.base import BaseAgent
from typing import Any, List, Dict, Optional
import os
import subprocess

class CodingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CODING",
            description="Responsible for executing code, running system commands (with permission), and git integration."
        )

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Executes code or git commands.
        """
        command_type = context.get("type", "unknown") if context else "unknown"
        script_path = context.get("script_path", "") if context else ""
        
        print(f"[{self.name}] Initiating coding protocol for: {task}")
        
        # NOTE: For safety, any actual execution must have user_confirmed=True from the UI context.
        # But for the purpose of scaffolding this agent, we will just echo for now unless confirmed.
        if context and context.get("user_confirmed"):
            if command_type == "python_script":
                try:
                    result = subprocess.run(["python", script_path], capture_output=True, text=True, timeout=30)
                    return {
                        "agent": self.name,
                        "status": "success",
                        "message": "Script executed successfully.",
                        "data": {"stdout": result.stdout, "stderr": result.stderr}
                    }
                except Exception as e:
                     return {
                        "agent": self.name,
                        "status": "error",
                        "message": f"Execution failed: {str(e)}"
                    }
                    
        return {
            "agent": self.name,
            "status": "pending_permission",
            "message": "I require explicit clearance to execute arbitrary code on this system, Sir.",
            "data": {"requested_task": task}
        }
