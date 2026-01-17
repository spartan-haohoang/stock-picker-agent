"""Push notification tool for sending notifications to users."""

import os
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import requests


class PushNotification(BaseModel):
    """A message to be sent to the user."""

    message: str = Field(..., description="The message to be sent to the user.")


class PushNotificationTool(BaseTool):
    """Tool for sending push notifications via Pushover."""

    name: str = "Send a Push Notification"
    description: str = "This tool is used to send a push notification to the user."

    args_schema: Type[BaseModel] = PushNotification

    def _run(self, message: str) -> str:
        """Send a push notification via Pushover API."""
        pushover_user = os.getenv("PUSHOVER_USER")
        pushover_token = os.getenv("PUSHOVER_TOKEN")
        pushover_url = "https://api.pushover.net/1/messages.json"

        # If credentials are not set, just log the message
        if not pushover_user or not pushover_token:
            print(f"Push notification (not sent - credentials not configured): {message}")
            return '{"notification": "skipped - credentials not configured"}'

        print(f"Push: {message}")
        payload = {
            "user": pushover_user,
            "token": pushover_token,
            "message": message,
        }

        try:
            response = requests.post(pushover_url, data=payload, timeout=10)
            response.raise_for_status()
            return '{"notification": "ok"}'
        except requests.exceptions.RequestException as e:
            print(f"Error sending push notification: {e}")
            return f'{{"notification": "error", "message": "{str(e)}"}}'