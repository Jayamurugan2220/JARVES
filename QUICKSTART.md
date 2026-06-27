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

## 6. PentAGI Integration (Cybersecurity / Pentesting)

JARVIS routes hacking, vulnerability scanning, and penetration-testing tasks to [PentAGI](https://github.com/vxcontrol/pentagi) — a sandboxed multi-agent pentest platform with 20+ security tools (nmap, metasploit, sqlmap, etc.).

### Install PentAGI (one-time)

**Option A — Windows installer (recommended):**

```powershell
mkdir d:\pentagi
cd d:\pentagi
# Download from https://pentagi.com/downloads/windows/amd64/installer-latest.zip
# Extract and run:
.\installer.exe
```

During setup, configure **Ollama** as the LLM provider so it shares models with JARVIS (`http://host.docker.internal:11434`).

**Option B — helper script:**

```powershell
cd d:\JARVES\scripts
.\setup-pentagi.ps1
```

### Create an API token

1. Open PentAGI at `https://localhost:8443`
2. Go to **Settings → PentAGI API → Create Token**
3. Copy the token into `apps/server/.env`:

```env
PENTAGI_URL=https://localhost:8443
PENTAGI_API_TOKEN=your_token_here
PENTAGI_MODEL_PROVIDER=ollama
PENTAGI_VERIFY_SSL=false
```

Restart the JARVIS backend after updating `.env`.

### Verify the connection

```powershell
curl http://localhost:8000/api/pentagi/status
```

### Example commands (in JARVIS CLI or desktop app)

- `Scan 192.168.1.1 for open ports and services`
- `Run a web vulnerability assessment on https://myapp.local`
- `Explain how to test for SQL injection on my staging site`

You will be prompted to **authorise** offensive security operations before PentAGI runs. Only test systems you own or have explicit permission to assess.

---

## 🛠 Troubleshooting
- **ModuleNotFoundError**: Run `pip install -r requirements.txt` in the backend folder.
- **Cargo not found**: Ensure you installed Rust and the terminal environment path is set as shown in Step 4.
- **Docker Errors**: Ensure Docker Desktop is running. If you get a "Dockerfile not found" error, run `docker-compose up -d db chroma n8n` instead to start only the background services.
