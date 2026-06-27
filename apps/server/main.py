from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import os
import psutil
from dotenv import load_dotenv
from database.session import engine
from database.models import Base
from agents.main_agent import MainJarvisAgent
from agents.file_agent import FileAgent
from agents.research_agent import ResearchAgent
from agents.coding_agent import CodingAgent
from agents.image_agent import ImageAgent
from agents.voice_agent import VoiceAgent
from agents.cybersecurity_agent import CybersecurityAgent
import json
import asyncio

# Load environment variables
load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="JARVIS AI Backend", version="2.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the generated directory for static files (like audio)
os.makedirs("generated", exist_ok=True)
app.mount("/generated", StaticFiles(directory="generated"), name="generated")

@app.get("/")
async def root():
    return {"status": "online", "message": "JARVIS System Core Active"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "2.0.0"}

# Initialize global JARVIS instance and specialized agents
jarvis_agent = MainJarvisAgent()
file_agent = FileAgent()
research_agent = ResearchAgent()
coding_agent = CodingAgent()
image_agent = ImageAgent()
voice_agent = VoiceAgent()
cybersecurity_agent = CybersecurityAgent()

jarvis_agent.register_agent(file_agent)
jarvis_agent.register_agent(research_agent)
jarvis_agent.register_agent(coding_agent)
jarvis_agent.register_agent(image_agent)
jarvis_agent.register_agent(voice_agent)
jarvis_agent.register_agent(cybersecurity_agent)

# ─── REST API ──────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    message: str

@app.post("/api/chat")
async def chat(req: ChatRequest):
    """HTTP fallback for WebSocket-less clients."""
    response = await jarvis_agent.execute(req.message)
    return response

@app.get("/api/pentagi/status")
async def pentagi_status():
    """Check connectivity to the PentAGI offensive-security backend."""
    from integrations.pentagi_client import PentAGIClient
    client = PentAGIClient()
    health = await client.health_check()
    return {
        "configured": client.configured,
        "url": client.base_url,
        **health,
    }

@app.get("/api/agents/status")
async def agents_status():
    """Returns real-time status snapshot of every registered agent."""
    agents = []
    all_agents = [
        jarvis_agent, file_agent, research_agent,
        coding_agent, image_agent, voice_agent, cybersecurity_agent
    ]
    cpu = psutil.cpu_percent(interval=None)
    mem = psutil.virtual_memory().percent

    for agent in all_agents:
        history_len = len(agent.get_history())
        load = min(100, history_len * 5)  # simple proxy for activity
        status = "Active" if history_len > 0 else "Idle"
        agents.append({
            "name": agent.name,
            "status": status,
            "load": load,
            "history_entries": history_len,
        })

    return {
        "agents": agents,
        "system": {"cpu": cpu, "memory": mem}
    }

# WebSocket for real-time interaction
@app.websocket("/ws/jarvis")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            raw = await websocket.receive_text()

            # Parse payload — may be plain text or JSON
            try:
                payload = json.loads(raw)
                task    = payload.get("task", raw)
                context = payload  # forward entire dict as context (carries user_confirmed etc.)
            except (json.JSONDecodeError, AttributeError):
                task    = raw
                context = None

            # Set streaming callback to send partial updates via websocket
            jarvis_agent.streaming.callback = lambda data: asyncio.create_task(websocket.send_text(json.dumps(data)))

            # Execute through main agent
            response = await jarvis_agent.execute(task, context)

            await websocket.send_text(json.dumps(response))
    except Exception as e:
        print(f"WebSocket error: {e}")

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
