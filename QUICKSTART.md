# 🚀 JARVIS Quickstart Guide

This guide provides the exact commands to get JARVIS up and running on your Windows machine.

---

## 1. Start Background Services (Docker)
Open a terminal and run:
```powershell
cd d:\JARVES\docker
docker-compose up -d
```
*This starts PostgreSQL, ChromaDB, and n8n.*

---

## 2. Start the AI Core (Ollama)
Ensure Ollama is installed, then run:
```powershell
# Start the Ollama service
ollama serve

# In another terminal, ensure the model is ready
ollama pull llama3
```

---

## 3. Start the Backend (FastAPI)
Open a new terminal and run:
```powershell
cd d:\JARVES\apps\server
.\venv\Scripts\Activate.ps1
python main.py
```
*The backend will be available at http://localhost:8000*

---

## 4. Start the Frontend (Tauri Desktop App)
Open a new terminal and run:
```powershell
# Ensure Rust is in your PATH for this session
$env:PATH = "$env:USERPROFILE\.cargo\bin;$env:PATH"

cd d:\JARVES\apps\desktop
npm run tauri dev
```
*Note: The first time you run this, it will take 5-10 minutes to compile. Subsequent runs are much faster.*

---

## 5. Alternative: Start the CLI (Terminal Mode)
If you prefer to use JARVIS directly in your terminal:
```powershell
# Open a new terminal
cd d:\JARVES\apps\server
.\venv\Scripts\Activate.ps1
python cli.py
```
*Note: Ensure Docker services (Step 1) and Ollama (Step 2) are running first.*

---

## 🛠 Troubleshooting
- **ModuleNotFoundError**: Run `pip install -r requirements.txt` in the backend folder.
- **Cargo not found**: Ensure you installed Rust and the terminal environment path is set as shown in Step 4.
- **Docker Errors**: Ensure Docker Desktop is running. If you get a "Dockerfile not found" error, run `docker-compose up -d db chroma n8n` instead to start only the background services.
