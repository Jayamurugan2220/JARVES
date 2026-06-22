from typing import Dict, Any, Optional

class PermissionManager:
    def __init__(self):
        # Sensitive categories that require explicit approval
        self.sensitive_categories = [
            "file_modification",
            "system_command",
            "browser_automation",
            "email_action",
            "external_api_call"
        ]

    def requires_approval(self, category: str) -> bool:
        return category in self.sensitive_categories

    def format_request(self, category: str, action: str, details: str) -> Dict[str, Any]:
        """
        Formats a response that the UI can interpret as a permission request.
        """
        return {
            "status": "pending_permission",
            "category": category,
            "action": action,
            "details": details,
            "message": f"Sir, I require your explicit approval to {action}."
        }
