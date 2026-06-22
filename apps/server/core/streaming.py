import json
from typing import Callable, Optional

class StreamingEngine:
    def __init__(self, callback: Optional[Callable] = None):
        """
        callback: A function that takes a Dict and sends it to the UI (e.g., via WebSocket)
        """
        self.callback = callback

    def update_status(self, message: str, stage: str = "processing"):
        if self.callback:
            self.callback({
                "type": "status_update",
                "stage": stage,
                "message": message
            })
        else:
            print(f"[Streaming] {stage.upper()}: {message}")

    async def stream_response(self, text: str):
        """
        In a real implementation, this would yield or callback chunks of text.
        """
        if self.callback:
            self.callback({
                "type": "partial_response",
                "content": text
            })
