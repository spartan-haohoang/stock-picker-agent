"""Pytest configuration and fixtures."""

import os
import pytest
from pathlib import Path
from unittest.mock import Mock, MagicMock, patch


# Set test environment variables
os.environ["OPENAI_API_KEY"] = "test-key-12345"
os.environ["SERPER_API_KEY"] = "test-serper-key-12345"


@pytest.fixture
def test_memory_dir(tmp_path):
    """Create a temporary directory for memory storage."""
    memory_dir = tmp_path / "memory"
    memory_dir.mkdir(parents=True)
    return memory_dir


@pytest.fixture
def test_output_dir(tmp_path):
    """Create a temporary directory for output files."""
    output_dir = tmp_path / "output"
    output_dir.mkdir(parents=True)
    return output_dir


@pytest.fixture
def sample_trending_companies():
    """Sample trending companies data."""
    return {
        "companies": [
            {
                "name": "Apple Inc.",
                "ticker": "AAPL",
                "reason": "New product launch",
            },
            {
                "name": "Microsoft Corporation",
                "ticker": "MSFT",
                "reason": "Cloud growth",
            },
        ]
    }


@pytest.fixture
def sample_research_data():
    """Sample research data."""
    return {
        "research_list": [
            {
                "name": "Apple Inc.",
                "market_position": "Leading technology company",
                "future_outlook": "Strong growth potential",
                "investment_potential": "High",
            },
            {
                "name": "Microsoft Corporation",
                "market_position": "Dominant cloud provider",
                "future_outlook": "Excellent prospects",
                "investment_potential": "Very High",
            },
        ]
    }


@pytest.fixture
def mock_crewai_agent():
    """Mock CrewAI Agent."""
    agent = MagicMock()
    agent.name = "test_agent"
    agent.role = "Test Role"
    agent.goal = "Test Goal"
    return agent


@pytest.fixture
def mock_crewai_crew():
    """Mock CrewAI Crew."""
    crew = MagicMock()
    crew.kickoff = MagicMock(return_value=MagicMock(raw="Test result"))
    return crew