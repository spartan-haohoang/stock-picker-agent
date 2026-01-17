"""Unit tests for PushNotificationTool."""

import os
import pytest
from unittest.mock import patch, MagicMock

from stock_picker_agent.tools.push_tool import PushNotificationTool, PushNotification


class TestPushNotification:
    """Test cases for PushNotification model."""

    @pytest.mark.unit
    def test_push_notification_model(self):
        """Test PushNotification model creation."""
        notification = PushNotification(message="Test message")

        assert notification.message == "Test message"

    @pytest.mark.unit
    def test_push_notification_required_field(self):
        """Test that message field is required."""
        with pytest.raises(Exception):  # Pydantic validation error
            PushNotification()


class TestPushNotificationTool:
    """Test cases for PushNotificationTool."""

    @pytest.mark.unit
    def test_tool_initialization(self):
        """Test PushNotificationTool initialization."""
        tool = PushNotificationTool()

        assert tool.name == "Send a Push Notification"
        assert "push notification" in tool.description.lower()
        assert tool.args_schema == PushNotification

    @pytest.mark.unit
    @patch("stock_picker_agent.tools.push_tool.requests.post")
    def test_run_with_credentials(self, mock_post):
        """Test _run method with credentials set."""
        # Set environment variables
        os.environ["PUSHOVER_USER"] = "test_user"
        os.environ["PUSHOVER_TOKEN"] = "test_token"

        mock_response = MagicMock()
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response

        tool = PushNotificationTool()
        result = tool._run("Test message")

        assert '{"notification": "ok"}' in result
        mock_post.assert_called_once()
        call_args = mock_post.call_args
        assert call_args[1]["data"]["message"] == "Test message"
        assert call_args[1]["data"]["user"] == "test_user"
        assert call_args[1]["data"]["token"] == "test_token"

        # Cleanup
        del os.environ["PUSHOVER_USER"]
        del os.environ["PUSHOVER_TOKEN"]

    @pytest.mark.unit
    def test_run_without_credentials(self):
        """Test _run method without credentials."""
        # Ensure credentials are not set
        if "PUSHOVER_USER" in os.environ:
            del os.environ["PUSHOVER_USER"]
        if "PUSHOVER_TOKEN" in os.environ:
            del os.environ["PUSHOVER_TOKEN"]

        tool = PushNotificationTool()
        result = tool._run("Test message")

        assert "skipped" in result or "credentials not configured" in result

    @pytest.mark.unit
    @patch("stock_picker_agent.tools.push_tool.requests.post")
    def test_run_with_request_error(self, mock_post):
        """Test _run method when request fails."""
        os.environ["PUSHOVER_USER"] = "test_user"
        os.environ["PUSHOVER_TOKEN"] = "test_token"

        mock_post.side_effect = Exception("Connection error")

        tool = PushNotificationTool()
        result = tool._run("Test message")

        assert "error" in result.lower()

        # Cleanup
        del os.environ["PUSHOVER_USER"]
        del os.environ["PUSHOVER_TOKEN"]

    @pytest.mark.unit
    @patch("stock_picker_agent.tools.push_tool.requests.post")
    def test_run_with_http_error(self, mock_post):
        """Test _run method when HTTP request fails."""
        os.environ["PUSHOVER_USER"] = "test_user"
        os.environ["PUSHOVER_TOKEN"] = "test_token"

        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = Exception("HTTP 400")
        mock_post.return_value = mock_response

        tool = PushNotificationTool()
        result = tool._run("Test message")

        assert "error" in result.lower()

        # Cleanup
        del os.environ["PUSHOVER_USER"]
        del os.environ["PUSHOVER_TOKEN"]