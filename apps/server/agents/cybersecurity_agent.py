import asyncio
import os
from typing import Any, Dict, Optional

from agents.base import BaseAgent
from integrations.pentagi_client import PentAGIClient


class CybersecurityAgent(BaseAgent):
    """
    Offensive security agent backed by PentAGI.
    Delegates penetration testing, vulnerability scanning, and security research
    to an isolated PentAGI instance via its REST/GraphQL API.
    """

    TERMINAL_STATUSES = {"completed", "done", "failed", "cancelled", "stopped", "error"}

    def __init__(self):
        super().__init__(
            name="CYBERSECURITY",
            description=(
                "Handles penetration testing, vulnerability assessment, security research, "
                "and ethical hacking workflows via PentAGI."
            ),
        )
        self.client = PentAGIClient()
        self.poll_interval = float(os.getenv("PENTAGI_POLL_INTERVAL", "10"))
        self.poll_timeout = float(os.getenv("PENTAGI_POLL_TIMEOUT", "120"))

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        print(f"[{self.name}] Security protocol initiated for: {task}")

        if not (context and context.get("user_confirmed")):
            return {
                "agent": self.name,
                "status": "pending_permission",
                "message": (
                    "Sir, offensive security operations require explicit authorisation. "
                    "Confirm only for systems you own or have written permission to test."
                ),
                "data": {"requested_task": task},
            }

        health = await self.client.health_check()
        if not health.get("available"):
            return {
                "agent": self.name,
                "status": "error",
                "message": (
                    "PentAGI is not available. Start PentAGI, set PENTAGI_URL and "
                    "PENTAGI_API_TOKEN in apps/server/.env, then retry.\n"
                    f"Details: {health.get('reason', 'unknown error')}"
                ),
            }

        try:
            flow = await self.client.create_flow(task)
            flow_id = flow["id"]
            self.add_to_history("user", task)
            self.add_to_history("assistant", f"Created PentAGI flow {flow_id}")

            final_flow = await self._wait_for_flow(flow_id)
            status = (final_flow.get("status") or flow.get("status") or "running").lower()
            ui_url = self.client.flow_ui_url(flow_id)

            summary = self._format_result(flow, final_flow, status, ui_url)
            return {
                "agent": self.name,
                "status": "success" if status not in ("failed", "error", "cancelled") else "error",
                "message": summary,
                "data": {
                    "flow_id": flow_id,
                    "flow_status": status,
                    "pentagi_url": ui_url,
                    "flow": final_flow or flow,
                },
            }
        except Exception as exc:
            return {
                "agent": self.name,
                "status": "error",
                "message": f"Security operation failed: {exc}",
            }

    async def _wait_for_flow(self, flow_id: str) -> Dict[str, Any]:
        elapsed = 0.0
        last_flow: Dict[str, Any] = {}

        while elapsed < self.poll_timeout:
            last_flow = await self.client.get_flow(flow_id)
            status = (last_flow.get("status") or "").lower()
            if status in self.TERMINAL_STATUSES:
                return last_flow
            await asyncio.sleep(self.poll_interval)
            elapsed += self.poll_interval

        return last_flow

    def _format_result(
        self,
        created: Dict[str, Any],
        final: Dict[str, Any],
        status: str,
        ui_url: str,
    ) -> str:
        title = final.get("title") or created.get("title") or "Security assessment"
        lines = [
            f"PentAGI flow created: **{title}**",
            f"Status: {status}",
            f"Monitor live progress: {ui_url}",
        ]

        report = final.get("report") or final.get("summary") or final.get("result")
        if isinstance(report, str) and report.strip():
            lines.append("")
            lines.append("Findings preview:")
            lines.append(report.strip()[:4000])

        if status in ("running", "pending", "active", ""):
            lines.append("")
            lines.append(
                "The assessment is still running in PentAGI. "
                "Open the link above for full output and the downloadable report."
            )

        return "\n".join(lines)
