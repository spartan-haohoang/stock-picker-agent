"""Unit tests for the StockPicker crew."""

import pytest
from pathlib import Path
from unittest.mock import Mock, MagicMock, patch

from stock_picker_agent.crew import (
    StockPicker,
    TrendingCompany,
    TrendingCompanyList,
    TrendingCompanyResearch,
    TrendingCompanyResearchList,
)


class TestStockPicker:
    """Test cases for StockPicker class."""

    @pytest.mark.unit
    def test_initialization_with_default_dirs(self, test_memory_dir, test_output_dir):
        """Test StockPicker initialization with default directories."""
        stock_picker = StockPicker()
        assert stock_picker.memory_dir == Path("./memory")
        assert stock_picker.output_dir == Path("./output")

    @pytest.mark.unit
    def test_initialization_with_custom_dirs(self, test_memory_dir, test_output_dir):
        """Test StockPicker initialization with custom directories."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )
        assert stock_picker.memory_dir == test_memory_dir
        assert stock_picker.output_dir == test_output_dir

    @pytest.mark.unit
    def test_initialization_creates_directories(self, tmp_path):
        """Test that initialization creates directories if they don't exist."""
        memory_dir = tmp_path / "new_memory"
        output_dir = tmp_path / "new_output"

        assert not memory_dir.exists()
        assert not output_dir.exists()

        stock_picker = StockPicker(
            memory_dir=str(memory_dir), output_dir=str(output_dir)
        )

        assert memory_dir.exists()
        assert output_dir.exists()

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Agent")
    @patch("stock_picker_agent.crew.SerperDevTool")
    def test_trending_company_finder_agent(
        self, mock_serper_tool, mock_agent, test_memory_dir, test_output_dir
    ):
        """Test trending_company_finder agent creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        # Mock the config
        stock_picker.agents_config = {
            "trending_company_finder": {
                "role": "Test Role",
                "goal": "Test Goal",
                "backstory": "Test Backstory",
                "llm": "openai/gpt-4o-mini",
            }
        }

        agent = stock_picker.trending_company_finder()

        # Verify agent was created (mocked)
        assert agent is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Agent")
    @patch("stock_picker_agent.crew.SerperDevTool")
    def test_financial_researcher_agent(
        self, mock_serper_tool, mock_agent, test_memory_dir, test_output_dir
    ):
        """Test financial_researcher agent creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.agents_config = {
            "financial_researcher": {
                "role": "Test Role",
                "goal": "Test Goal",
                "backstory": "Test Backstory",
                "llm": "openai/gpt-4o-mini",
            }
        }

        agent = stock_picker.financial_researcher()

        assert agent is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Agent")
    @patch("stock_picker_agent.crew.PushNotificationTool")
    def test_stock_picker_agent(
        self, mock_push_tool, mock_agent, test_memory_dir, test_output_dir
    ):
        """Test stock_picker agent creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.agents_config = {
            "stock_picker": {
                "role": "Test Role",
                "goal": "Test Goal",
                "backstory": "Test Backstory",
                "llm": "openai/gpt-4o-mini",
            }
        }

        agent = stock_picker.stock_picker()

        assert agent is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Task")
    def test_find_trending_companies_task(
        self, mock_task, test_memory_dir, test_output_dir
    ):
        """Test find_trending_companies task creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.tasks_config = {
            "find_trending_companies": {
                "description": "Find companies",
                "expected_output": "List of companies",
                "agent": "trending_company_finder",
                "output_file": "output/trending_companies.json",
            }
        }

        task = stock_picker.find_trending_companies()

        assert task is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Task")
    def test_research_trending_companies_task(
        self, mock_task, test_memory_dir, test_output_dir
    ):
        """Test research_trending_companies task creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.tasks_config = {
            "research_trending_companies": {
                "description": "Research companies",
                "expected_output": "Research report",
                "agent": "financial_researcher",
                "output_file": "output/research_report.json",
            }
        }

        task = stock_picker.research_trending_companies()

        assert task is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Task")
    def test_pick_best_company_task(
        self, mock_task, test_memory_dir, test_output_dir
    ):
        """Test pick_best_company task creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.tasks_config = {
            "pick_best_company": {
                "description": "Pick best company",
                "expected_output": "Decision",
                "agent": "stock_picker",
                "output_file": "output/decision.md",
            }
        }

        task = stock_picker.pick_best_company()

        assert task is not None

    @pytest.mark.unit
    @patch("stock_picker_agent.crew.Crew")
    @patch("stock_picker_agent.crew.Agent")
    @patch("stock_picker_agent.crew.LongTermMemory")
    @patch("stock_picker_agent.crew.ShortTermMemory")
    @patch("stock_picker_agent.crew.EntityMemory")
    def test_crew_creation(
        self,
        mock_entity_memory,
        mock_short_term_memory,
        mock_long_term_memory,
        mock_agent,
        mock_crew,
        test_memory_dir,
        test_output_dir,
    ):
        """Test crew creation."""
        stock_picker = StockPicker(
            memory_dir=str(test_memory_dir), output_dir=str(test_output_dir)
        )

        stock_picker.agents_config = {
            "manager": {
                "role": "Manager",
                "goal": "Manage",
                "backstory": "Manager backstory",
                "llm": "openai/gpt-4o",
            }
        }

        # Mock agents and tasks
        stock_picker.agents = [MagicMock(), MagicMock(), MagicMock()]
        stock_picker.tasks = [MagicMock(), MagicMock(), MagicMock()]

        crew = stock_picker.crew()

        assert crew is not None


class TestPydanticModels:
    """Test cases for Pydantic models."""

    @pytest.mark.unit
    def test_trending_company_model(self):
        """Test TrendingCompany model."""
        company = TrendingCompany(
            name="Apple Inc.", ticker="AAPL", reason="New product launch"
        )

        assert company.name == "Apple Inc."
        assert company.ticker == "AAPL"
        assert company.reason == "New product launch"

    @pytest.mark.unit
    def test_trending_company_list_model(self):
        """Test TrendingCompanyList model."""
        companies = TrendingCompanyList(
            companies=[
                TrendingCompany(
                    name="Apple Inc.", ticker="AAPL", reason="New product launch"
                ),
                TrendingCompany(
                    name="Microsoft Corporation",
                    ticker="MSFT",
                    reason="Cloud growth",
                ),
            ]
        )

        assert len(companies.companies) == 2
        assert companies.companies[0].name == "Apple Inc."

    @pytest.mark.unit
    def test_trending_company_research_model(self):
        """Test TrendingCompanyResearch model."""
        research = TrendingCompanyResearch(
            name="Apple Inc.",
            market_position="Leading technology company",
            future_outlook="Strong growth potential",
            investment_potential="High",
        )

        assert research.name == "Apple Inc."
        assert research.market_position == "Leading technology company"
        assert research.future_outlook == "Strong growth potential"
        assert research.investment_potential == "High"

    @pytest.mark.unit
    def test_trending_company_research_list_model(self):
        """Test TrendingCompanyResearchList model."""
        research_list = TrendingCompanyResearchList(
            research_list=[
                TrendingCompanyResearch(
                    name="Apple Inc.",
                    market_position="Leading technology company",
                    future_outlook="Strong growth potential",
                    investment_potential="High",
                ),
                TrendingCompanyResearch(
                    name="Microsoft Corporation",
                    market_position="Dominant cloud provider",
                    future_outlook="Excellent prospects",
                    investment_potential="Very High",
                ),
            ]
        )

        assert len(research_list.research_list) == 2
        assert research_list.research_list[0].name == "Apple Inc."