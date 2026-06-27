from typing import Dict, Any, List, Optional
import os
import asyncio
from agents.base import BaseAgent
from core.router import TaskRouter, TaskClassification
from core.registry import AgentRegistry
from core.memory import MemoryLayer
from core.permissions import PermissionManager
from core.engine import ParallelExecutionEngine
from core.streaming import StreamingEngine
from core.translator import SarvamTranslator
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

class Orchestrator(BaseAgent):
    def __init__(self):
        super().__init__(
            name="JARVIS-Orchestrator",
            description="The central nervous system of JARVIS. Manages routing, orchestration, and execution."
        )
        
        # Initialize Core components
        ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.llm = ChatOllama(model="llama3.1", base_url=ollama_host)
        
        self.router = TaskRouter(self.llm)
        self.registry = AgentRegistry()
        self.memory = MemoryLayer()
        self.permissions = PermissionManager()
        self.engine = ParallelExecutionEngine()
        self.streaming = StreamingEngine()
        self.translator = SarvamTranslator()
        
        self.system_prompt = SystemMessage(content="""
        You are JARVIS, a highly intelligent, proactive AI operating assistant.
        You coordinate multiple specialized agents to achieve user goals efficiently.
        Always respond with a sophisticated, professional British tone.
        """)

    def _is_likely_indian_language(self, text: str) -> bool:
        """Check if text contains non-ASCII characters typical of Indian scripts."""
        for char in text:
            code = ord(char)
            # Devanagari, Bengali, Gurmukhi, Gujarati, Oriya, Tamil, Telugu, Kannada, Malayalam
            if 0x0900 <= code <= 0x0D7F:
                return True
            # Urdu / Arabic script
            if 0x0600 <= code <= 0x06FF:
                return True
        return False

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        # 1. Start Streaming status
        self.streaming.update_status("Analyzing request...", "routing")
        
        # 2. Detect and translate Indian language input to English
        detected_lang = None
        original_task = task
        
        if self._is_likely_indian_language(task) and self.translator.api_key:
            self.streaming.update_status("Translating your message...", "translating")
            translate_result = await self.translator.to_english(task)
            if "error" not in translate_result:
                detected_lang = translate_result.get("detected_language")
                task = translate_result.get("translated_text", task)
                print(f"[Translator] {detected_lang} → en-IN: {task}")
            else:
                print(f"[Translator] Translation failed, proceeding with original text")
        
        # 3. Record in Memory
        self.memory.add_short_term("user", task)
        
        # 4. Route Task
        classification: TaskClassification = await self.router.route(task)
        self.streaming.update_status(f"Task classified as {classification.category}", "planning")
        
        # 5. Check for Permissions if needed
        user_confirmed = bool(context and context.get("user_confirmed"))
        if classification.security_level == "High" and not user_confirmed:
            return {
                **self.permissions.format_request(
                    classification.category,
                    "execute high-security operation",
                    f"Task requires {', '.join(classification.required_tools)}",
                ),
                "data": {"requested_task": original_task},
            }

        # 6. Coordinate Agents
        agent_mapping = {
            "File Operations": "FILE",
            "Research": "RESEARCH",
            "Coding": "CODING",
            "Image Generation": "IMAGE",
            "Voice": "VOICE",
            "Cybersecurity": "CYBERSECURITY",
        }
        
        agent_name = agent_mapping.get(classification.category)
        sub_agent_output = ""
        
        agent_data = {}
        if agent_name and self.registry.is_registered(agent_name):
            self.streaming.update_status(f"Delegating to {agent_name} Agent...", "execution")
            agent = self.registry.get_agent(agent_name)
            res = await agent.execute(task, context)
            
            if res.get("status") == "pending_permission":
                return res
            
            sub_agent_output = f"\n\n[Agent {agent_name} Output: {res.get('message', '')}]"
            agent_data = res.get("data", {})

        # 7. Final LLM Synthesis
        self.streaming.update_status("Synthesizing final response...", "synthesis")
        
        messages = [self.system_prompt]
        # Add historical context from memory
        for msg in self.memory.get_short_term()[:-1]:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            elif msg["role"] == "assistant":
                messages.append(AIMessage(content=msg["content"]))
        
        final_prompt = task + sub_agent_output
        messages.append(HumanMessage(content=final_prompt))
        
        try:
            llm_response = await self.llm.ainvoke(messages)
            response_text = llm_response.content
        except Exception as e:
            response_text = f"Sir, I encountered an error during synthesis: {e}"

        # 8. Translate response back to user's native language
        if detected_lang and detected_lang != "en-IN" and self.translator.api_key:
            self.streaming.update_status("Translating response to your language...", "translating_back")
            back_result = await self.translator.from_english(response_text, target_lang=detected_lang)
            if "error" not in back_result:
                response_text = back_result.get("translated_text", response_text)
                print(f"[Translator] en-IN → {detected_lang}: done")

        self.memory.add_short_term("assistant", response_text)
        
        return {
            "agent": "JARVIS",
            "status": "success",
            "message": response_text,
            "classification": classification.dict(),
            "data": agent_data,
            "language": detected_lang
        }
