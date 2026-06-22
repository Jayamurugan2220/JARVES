import os
import re
import glob
import subprocess
import platform
from agents.base import BaseAgent
from typing import Any, Dict, Optional


# Common screenshot/download paths on Windows
SEARCH_ROOTS = [
    os.path.expanduser("~/Pictures/Screenshots"),
    os.path.expanduser("~/Pictures"),
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Downloads"),
    os.path.expanduser("~/OneDrive/Pictures/Screenshots"),
]

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp"}


class FileAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="FILE",
            description="Manages files: open, read, write, search, list — with user permission for sensitive actions."
        )

    # ─── Public entry point ────────────────────────────────────────────────
    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        ctx = context or {}
        command = ctx.get("command", "auto")      # auto → inferred from task text
        path    = ctx.get("path", "")

        # Auto-detect intent from natural language
        if command == "auto":
            command, path = self._infer_intent(task, path)

        print(f"[FILE] command={command!r}  path={path!r}")

        # ── Commands that don't need permission ──
        if command == "search":
            return self._search_files(path or task)

        if command == "list":
            return self._list_dir(path or os.path.expanduser("~/Desktop"))

        # ── Commands that DO need permission ──
        if not ctx.get("user_confirmed"):
            return {
                "agent": self.name,
                "status": "pending_permission",
                "message": f"JARVIS wants to '{command}' → {path or '(auto-found file)'}",
                "data": {"requested_task": task, "command": command, "path": path}
            }

        try:
            if command == "open":
                return self._open_file(path)
            elif command == "read":
                return self._read_file(path)
            elif command == "write":
                return self._write_file(path, ctx.get("content", ""))
            elif command == "delete":
                return self._delete_file(path)
            else:
                return {"agent": self.name, "status": "error", "message": f"Unknown command: {command}"}
        except Exception as e:
            return {"agent": self.name, "status": "error", "message": str(e)}

    # ─── Intent inference ─────────────────────────────────────────────────
    def _infer_intent(self, task: str, path: str):
        t = task.lower()

        # "open" intent
        if any(w in t for w in ["open", "show", "launch", "display", "view"]):
            if not path:
                path = self._extract_path_hint(task)
            return "open", path

        # "read" intent
        if any(w in t for w in ["read", "content of", "what's in", "print"]):
            if not path:
                path = self._extract_path_hint(task)
            return "read", path

        # "list" intent
        if any(w in t for w in ["list", "ls", "dir", "files in"]):
            return "list", self._extract_path_hint(task) or os.path.expanduser("~/Desktop")

        # "search" intent
        if any(w in t for w in ["find", "search", "where is", "locate"]):
            return "search", self._extract_path_hint(task) or task

        return "auto", path

    def _extract_path_hint(self, task: str) -> str:
        """Try to find a file name or path mentioned in the task string."""
        # Explicit path-like strings
        path_match = re.search(r'[A-Za-z]:\\[\S]+|/[\S]+', task)
        if path_match:
            return path_match.group(0)

        # Known keywords
        t = task.lower()
        if "screenshot" in t or "screen shot" in t or "screen capture" in t:
            return self._find_latest(SEARCH_ROOTS, IMAGE_EXTS)
        if "desktop" in t:
            return os.path.expanduser("~/Desktop")
        if "download" in t:
            return os.path.expanduser("~/Downloads")
        if "picture" in t or "photo" in t or "image" in t:
            return self._find_latest(SEARCH_ROOTS, IMAGE_EXTS)

        # Try to extract a bare filename token (anything ending in a known ext)
        for token in task.split():
            if any(token.lower().endswith(ext) for ext in IMAGE_EXTS | {".txt", ".pdf", ".docx", ".csv", ".py"}):
                return token

        return ""

    # ─── Helpers ──────────────────────────────────────────────────────────
    def _find_latest(self, roots: list, exts: set) -> str:
        """Return the most recently modified file matching the given extensions across roots."""
        candidates = []
        for root in roots:
            if not os.path.isdir(root):
                continue
            for ext in exts:
                candidates.extend(glob.glob(os.path.join(root, f"*{ext}")))
        if not candidates:
            return ""
        return max(candidates, key=os.path.getmtime)

    def _open_file(self, path: str) -> Dict[str, Any]:
        """Open a file with its default OS application."""
        if not path:
            return {"agent": self.name, "status": "error", "message": "No file path resolved. Please specify the file name or location."}
        if not os.path.exists(path):
            return {"agent": self.name, "status": "error", "message": f"File not found: {path}"}

        if platform.system() == "Windows":
            os.startfile(path)
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])

        return {
            "agent": self.name,
            "status": "success",
            "message": f"Opened '{os.path.basename(path)}' with the default application, Sir."
        }

    def _read_file(self, path: str) -> Dict[str, Any]:
        if not os.path.exists(path):
            return {"agent": self.name, "status": "error", "message": f"File not found: {path}"}
        with open(path, "r", errors="replace") as f:
            content = f.read(4000)  # cap at 4 KB for context window
        return {"agent": self.name, "status": "success", "message": content}

    def _write_file(self, path: str, content: str) -> Dict[str, Any]:
        with open(path, "w") as f:
            f.write(content)
        return {"agent": self.name, "status": "success", "message": f"File written: {path}"}

    def _delete_file(self, path: str) -> Dict[str, Any]:
        if not os.path.exists(path):
            return {"agent": self.name, "status": "error", "message": f"File not found: {path}"}
        os.remove(path)
        return {"agent": self.name, "status": "success", "message": f"Deleted: {path}"}

    def _search_files(self, query: str) -> Dict[str, Any]:
        """Scan common user dirs for files matching the query string."""
        roots = [os.path.expanduser("~")]
        matches = []
        query_lower = query.lower()
        for root in roots:
            for dirpath, _, filenames in os.walk(root):
                # Skip hidden / system dirs
                if any(part.startswith(".") or part in ("AppData", "node_modules") for part in dirpath.split(os.sep)):
                    continue
                for fname in filenames:
                    if query_lower in fname.lower():
                        matches.append(os.path.join(dirpath, fname))
                if len(matches) >= 10:
                    break
        if not matches:
            return {"agent": self.name, "status": "success", "message": f"No files found matching '{query}'."}
        result = "\n".join(matches[:10])
        return {"agent": self.name, "status": "success", "message": f"Found {len(matches)} match(es):\n{result}", "data": {"files": matches}}

    def _list_dir(self, path: str) -> Dict[str, Any]:
        if not os.path.isdir(path):
            return {"agent": self.name, "status": "error", "message": f"Not a directory: {path}"}
        items = os.listdir(path)[:30]
        listing = "\n".join(items)
        return {"agent": self.name, "status": "success", "message": f"Contents of {path}:\n{listing}"}
