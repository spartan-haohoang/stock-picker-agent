"""Integration tests for Stock Picker Agent."""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock


@pytest.mark.integration
@patch("stock_picker_agent.crew.SerperDevTool")
@patch("stock_picker_agent.crew.Agent")
@patch("stock_picker_agent.crew.Crew")
def test_full_workflow(mock_crew_class, mock_agent_class, mock_serper_tool):
    """Test the full workflow from initialization to execution."""
    from stock_picker_agent.crew import StockPicker

    # Setup mocks
    mock_crew_instance = MagicMock()
    mock_result = MagicMock()
    mock_result.raw = "Test analysis result"
    mock_crew_instance.kickoff.return_value = mock_result
    mock_crew_class.return_value = mock_crew_instance

    # Create stock picker
    stock_picker = StockPicker(memory_dir="./test_memory", output_dir="./test_output")

    # Get crew
    crew = stock_picker.crew()

    # Run analysis
    inputs = {"sector": "Technology", "current_date": "2024-01-01"}
    result = crew.kickoff(inputs=inputs)

    # Verify
    assert result is not None
    assert result.raw == "Test analysis result"
    mock_crew_instance.kickoff.assert_called_once_with(inputs=inputs)


@pytest.mark.integration
def test_directory_creation():
    """Test that directories are created when needed."""
    import tempfile
    from stock_picker_agent.crew import StockPicker

    with tempfile.TemporaryDirectory() as tmpdir:
        memory_dir = Path(tmpdir) / "memory"
        output_dir = Path(tmpdir) / "output"

        assert not memory_dir.exists()
        assert not output_dir.exists()

        stock_picker = StockPicker(
            memory_dir=str(memory_dir), output_dir=str(output_dir)
        )

        assert memory_dir.exists()
        assert output_dir.exists()


@pytest.mark.integration
@patch("stock_picker_agent.tools.push_tool.requests.post")
def test_push_notification_integration(mock_post):
    """Test push notification tool integration."""
    import os
    from stock_picker_agent.tools.push_tool import PushNotificationTool

    # Set credentials
    os.environ["PUSHOVER_USER"] = "test_user"
    os.environ["PUSHOVER_TOKEN"] = "test_token"

    # Mock successful response
    mock_response = MagicMock()
    mock_response.raise_for_status = MagicMock()
    mock_post.return_value = mock_response

    # Test tool
    tool = PushNotificationTool()
    result = tool._run("Integration test message")

    # Verify
    assert '{"notification": "ok"}' in result
    mock_post.assert_called_once()

    # Cleanup
    del os.environ["PUSHOVER_USER"]
    del os.environ["PUSHOVER_TOKEN"]