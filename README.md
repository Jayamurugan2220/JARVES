# JARVIS - AI Personal Operating System

JARVIS (Just A Rather Very Intelligent System) is a multi-agent AI assistant designed to integrate seamlessly into your desktop workflow. Inspired by the Iron Man AI, it combines voice control, long-term memory, and autonomous task execution.

## 🚀 Key Features

*   **Multi-Agent Architecture**: Discrete agents for Research, Coding, Files, Images, Voice, and Cybersecurity (PentAGI).
*   **Voice Integration**: Local STT/TTS using Whisper and Piper.
*   **Futuristic Dashboard**: React + Three.js based holographic UI.
*   **Autonomous Planning**: ReAct framework for complex task solving.
*   **Long-Term Memory**: Persistent context via PostgreSQL and ChromaDB.
*   **Workflow Automation**: n8n integration for cross-platform tasks.

## 🛠 Tech Stack

*   **Frontend**: React, TypeScript, Tauri, Tailwind CSS, Three.js
*   **Backend**: Python, FastAPI, LangChain, LangGraph
*   **Database**: PostgreSQL, ChromaDB
*   **Automation**: n8n, Playwright
*   **Audio**: Whisper.cpp, Piper TTS
*   **Deployment**: Docker Compose

## 📦 Installation

### Prerequisites
*   Node.js 18+
*   Python 3.10+
*   Docker & Docker Compose
*   Rust (for Tauri builds)

### Step-by-Step Execution
1.  **Background Services (Docker)**
    ```powershell
    cd d:\JARVES\docker
    docker-compose up -d
    ```
2.  **AI core (Ollama)**
    ```powershell
    ollama serve
    # Then pull model: ollama pull llama3
    ```
3.  **Backend**
    ```powershell
    cd d:\JARVES\apps\server
    .\venv\Scripts\Activate.ps1
    python main.py
    ```
4.  **Frontend**
    ```powershell
    # Ensure cargo is in PATH
    $env:PATH = "$env:USERPROFILE\.cargo\bin;$env:PATH"
    cd d:\JARVES\apps\desktop
    npm run tauri dev
    ```


## 🛡 Security & Permissions

JARVIS operates on a **Confirmed Execution** model. Any file system modification or sensitive API call will trigger a permission dialog.

## 🧠 Memory & Efficiency
The **Efficiency Engine** tracks task success and duration, learning your preferences over time to suggest automated workflows for recurring tasks.

---
*Created with ❤️ by Antigravity AI*
