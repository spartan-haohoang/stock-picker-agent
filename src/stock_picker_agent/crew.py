"""Stock Picker Crew implementation using CrewAI."""

import os
from pathlib import Path
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from pydantic import BaseModel, Field
from typing import List
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage

from .tools.push_tool import PushNotificationTool


class TrendingCompany(BaseModel):
    """A company that is in the news and attracting attention."""

    name: str = Field(description="Company name")
    ticker: str = Field(description="Stock ticker symbol")
    reason: str = Field(description="Reason this company is trending in the news")


class TrendingCompanyList(BaseModel):
    """List of multiple trending companies that are in the news."""

    companies: List[TrendingCompany] = Field(
        description="List of companies trending in the news"
    )


class TrendingCompanyResearch(BaseModel):
    """Detailed research on a company."""

    name: str = Field(description="Company name")
    market_position: str = Field(
        description="Current market position and competitive analysis"
    )
    future_outlook: str = Field(description="Future outlook and growth prospects")
    investment_potential: str = Field(
        description="Investment potential and suitability for investment"
    )


class TrendingCompanyResearchList(BaseModel):
    """A list of detailed research on all the companies."""

    research_list: List[TrendingCompanyResearch] = Field(
        description="Comprehensive research on all trending companies"
    )


@CrewBase
class StockPicker:
    """StockPicker crew for finding and analyzing trending companies."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self, memory_dir: str = "./memory", output_dir: str = "./output"):
        """Initialize StockPicker with custom memory and output directories."""
        self.memory_dir = Path(memory_dir)
        self.output_dir = Path(output_dir)
        # Ensure directories exist
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    @agent
    def trending_company_finder(self) -> Agent:
        """Agent that finds trending companies in the news."""
        return Agent(
            config=self.agents_config["trending_company_finder"],
            tools=[SerperDevTool()],
            memory=True,
        )

    @agent
    def financial_researcher(self) -> Agent:
        """Agent that researches companies in detail."""
        return Agent(
            config=self.agents_config["financial_researcher"],
            tools=[SerperDevTool()],
        )

    @agent
    def stock_picker(self) -> Agent:
        """Agent that picks the best company for investment."""
        return Agent(
            config=self.agents_config["stock_picker"],
            tools=[PushNotificationTool()],
            memory=True,
        )

    @task
    def find_trending_companies(self) -> Task:
        """Task to find trending companies."""
        task_config = dict(self.tasks_config["find_trending_companies"])
        # Update output file path to use custom output directory
        if "output_file" in task_config:
            task_config["output_file"] = str(
                self.output_dir / Path(task_config["output_file"]).name
            )
        return Task(
            config=task_config,
            output_pydantic=TrendingCompanyList,
        )

    @task
    def research_trending_companies(self) -> Task:
        """Task to research trending companies."""
        task_config = dict(self.tasks_config["research_trending_companies"])
        # Update output file path to use custom output directory
        if "output_file" in task_config:
            task_config["output_file"] = str(
                self.output_dir / Path(task_config["output_file"]).name
            )
        return Task(
            config=task_config,
            output_pydantic=TrendingCompanyResearchList,
        )

    @task
    def pick_best_company(self) -> Task:
        """Task to pick the best company for investment."""
        task_config = dict(self.tasks_config["pick_best_company"])
        # Update output file path to use custom output directory
        if "output_file" in task_config:
            task_config["output_file"] = str(
                self.output_dir / Path(task_config["output_file"]).name
            )
        return Task(
            config=task_config,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StockPicker crew."""
        import os

        # Set CHROMA_OPENAI_API_KEY if OPENAI_API_KEY is set
        # This is required for ChromaDB's OpenAI embedding function
        if "OPENAI_API_KEY" in os.environ and "CHROMA_OPENAI_API_KEY" not in os.environ:
            os.environ["CHROMA_OPENAI_API_KEY"] = os.environ["OPENAI_API_KEY"]

        manager = Agent(
            config=self.agents_config["manager"],
            allow_delegation=True,
        )

        # Memory storage paths
        ltm_db_path = str(self.memory_dir / "long_term_memory_storage.db")
        rag_storage_path = str(self.memory_dir)

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager,
            memory=True,
            # Embedder configuration for memory (newer CrewAI format)
            embedder={
                "provider": "openai",
                "config": {
                    "model": "text-embedding-3-small",
                },
            },
            # Long-term memory for persistent storage across sessions
            long_term_memory=LongTermMemory(
                storage=LTMSQLiteStorage(db_path=ltm_db_path)
            ),
            # Short-term memory for current context using RAG
            # Note: embedder_config is now set via embedder parameter above
            short_term_memory=ShortTermMemory(
                storage=RAGStorage(
                    type="short_term",
                    path=rag_storage_path,
                )
            ),
            # Entity memory for tracking key information about entities
            entity_memory=EntityMemory(
                storage=RAGStorage(
                    type="short_term",
                    path=rag_storage_path,
                )
            ),
        )