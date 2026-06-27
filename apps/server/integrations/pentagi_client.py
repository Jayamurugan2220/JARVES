import os
from typing import Any, Dict, List, Optional

import httpx


class PentAGIClient:
    """HTTP client for the PentAGI REST and GraphQL APIs."""

    def __init__(
        self,
        base_url: Optional[str] = None,
        api_token: Optional[str] = None,
        verify_ssl: Optional[bool] = None,
        timeout: float = 60.0,
    ):
        self.base_url = (base_url or os.getenv("PENTAGI_URL", "https://localhost:8443")).rstrip("/")
        self.api_token = api_token or os.getenv("PENTAGI_API_TOKEN", "")
        if verify_ssl is None:
            verify_ssl = os.getenv("PENTAGI_VERIFY_SSL", "false").lower() in ("1", "true", "yes")
        self.verify_ssl = verify_ssl
        self.timeout = timeout

    @property
    def configured(self) -> bool:
        return bool(self.api_token)

    def _headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json",
        }

    async def health_check(self) -> Dict[str, Any]:
        if not self.configured:
            return {"available": False, "reason": "PENTAGI_API_TOKEN is not set"}

        try:
            async with httpx.AsyncClient(verify=self.verify_ssl, timeout=self.timeout) as client:
                response = await client.get(
                    f"{self.base_url}/api/v1/flows",
                    headers=self._headers(),
                )
                if response.status_code == 401:
                    return {"available": False, "reason": "Invalid PentAGI API token"}
                response.raise_for_status()
                return {"available": True, "url": self.base_url}
        except httpx.ConnectError:
            return {
                "available": False,
                "reason": f"Cannot reach PentAGI at {self.base_url}. Is it running?",
            }
        except Exception as exc:
            return {"available": False, "reason": str(exc)}

    async def create_flow(self, task: str, model_provider: Optional[str] = None) -> Dict[str, Any]:
        provider = model_provider or os.getenv("PENTAGI_MODEL_PROVIDER", "ollama")
        query = """
        mutation CreateFlow($provider: String!, $input: String!) {
          createFlow(modelProvider: $provider, input: $input) {
            id
            title
            status
            createdAt
          }
        }
        """
        payload = {
            "query": query,
            "variables": {"provider": provider, "input": task},
        }

        async with httpx.AsyncClient(verify=self.verify_ssl, timeout=self.timeout) as client:
            response = await client.post(
                f"{self.base_url}/api/v1/graphql",
                json=payload,
                headers=self._headers(),
            )
            response.raise_for_status()
            body = response.json()

        if body.get("errors"):
            raise RuntimeError(body["errors"][0].get("message", "GraphQL error"))

        flow = body.get("data", {}).get("createFlow")
        if not flow:
            raise RuntimeError("PentAGI did not return a flow")

        return flow

    async def get_flow(self, flow_id: str) -> Dict[str, Any]:
        async with httpx.AsyncClient(verify=self.verify_ssl, timeout=self.timeout) as client:
            response = await client.get(
                f"{self.base_url}/api/v1/flows/{flow_id}",
                headers=self._headers(),
            )
            response.raise_for_status()
            return response.json()

    async def list_flows(self) -> List[Dict[str, Any]]:
        async with httpx.AsyncClient(verify=self.verify_ssl, timeout=self.timeout) as client:
            response = await client.get(
                f"{self.base_url}/api/v1/flows",
                headers=self._headers(),
            )
            response.raise_for_status()
            body = response.json()
            return body.get("flows", body if isinstance(body, list) else [])

    def flow_ui_url(self, flow_id: str) -> str:
        return f"{self.base_url}/flows/{flow_id}"
