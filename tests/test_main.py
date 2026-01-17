"""Unit tests for main.py."""

import pytest
from unittest.mock import patch, MagicMock
from pathlib import Path

from stock_picker_agent.main import run


class TestMain:
    """Test cases for main module."""

    @pytest.mark.unit
    @patch("stock_picker_agent.main.StockPicker")
    def test_run_with_default_sector(self, mock_stock_picker_class):
        """Test run function with default sector."""
        mock_crew_instance = MagicMock()
        mock_crew = MagicMock()
        mock_crew.kickoff.return_value = MagicMock(raw="Test result")
        mock_crew_instance.crew.return_value = mock_crew
        mock_stock_picker_class.return_value = mock_crew_instance

        result = run()

        assert result is not None
        mock_stock_picker_class.assert_called_once()
        mock_crew.kickoff.assert_called_once()

    @pytest.mark.unit
    @patch("stock_picker_agent.main.StockPicker")
    def test_run_with_custom_sector(self, mock_stock_picker_class):
        """Test run function with custom sector."""
        mock_crew_instance = MagicMock()
        mock_crew = MagicMock()
        mock_crew.kickoff.return_value = MagicMock(raw="Test result")
        mock_crew_instance.crew.return_value = mock_crew
        mock_stock_picker_class.return_value = mock_crew_instance

        result = run(sector="Healthcare")

        assert result is not None
        call_args = mock_crew.kickoff.call_args
        assert call_args[1]["inputs"]["sector"] == "Healthcare"

    @pytest.mark.unit
    @patch("stock_picker_agent.main.StockPicker")
    def test_run_with_custom_directories(self, mock_stock_picker_class):
        """Test run function with custom directories."""
        mock_crew_instance = MagicMock()
        mock_crew = MagicMock()
        mock_crew.kickoff.return_value = MagicMock(raw="Test result")
        mock_crew_instance.crew.return_value = mock_crew
        mock_stock_picker_class.return_value = mock_crew_instance

        result = run(memory_dir="./test_memory", output_dir="./test_output")

        assert result is not None
        mock_stock_picker_class.assert_called_once_with(
            memory_dir="./test_memory", output_dir="./test_output"
        )

    @pytest.mark.unit
    @patch("stock_picker_agent.main.StockPicker")
    def test_run_includes_current_date(self, mock_stock_picker_class):
        """Test that run includes current date in inputs."""
        mock_crew_instance = MagicMock()
        mock_crew = MagicMock()
        mock_crew.kickoff.return_value = MagicMock(raw="Test result")
        mock_crew_instance.crew.return_value = mock_crew
        mock_stock_picker_class.return_value = mock_crew_instance

        run(sector="Technology")

        call_args = mock_crew.kickoff.call_args
        inputs = call_args[1]["inputs"]
        assert "sector" in inputs
        assert "current_date" in inputs
        assert inputs["sector"] == "Technology"