# Stock Picker Agent 📈

An AI-powered investment research and stock selection agent built with CrewAI. This agent uses a team of specialized AI agents to find trending companies, conduct comprehensive financial research, and select the best investment opportunities.

## Features

- 🔍 **Trending Company Discovery**: Automatically finds companies trending in the news
- 📊 **Comprehensive Research**: Deep financial analysis of each company
- 🎯 **Smart Selection**: AI-powered selection of the best investment opportunity
- 💾 **Memory System**: Long-term and short-term memory for learning from past analyses
- 🚀 **Streamlit UI**: Beautiful web interface for easy interaction
- 🐳 **Docker Support**: Fully containerized for easy deployment
- 🧪 **Test Coverage**: Comprehensive test suite with TDD approach

## Architecture

The Stock Picker Agent uses a hierarchical crew of specialized agents:

1. **Trending Company Finder**: Searches for companies trending in the news
2. **Financial Researcher**: Conducts detailed financial analysis
3. **Stock Picker**: Selects the best investment opportunity
4. **Manager**: Coordinates and delegates tasks

## Prerequisites

- Python 3.10, 3.11, or 3.12
- [UV](https://docs.astral.sh/uv/) package manager
- Docker and Docker Compose (for containerized deployment)
- OpenAI API key
- Serper API key (for web search)

## Quick Start

### Option 1: Using Docker (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd stock-picker-agent
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

3. **Build and run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

4. **Access the application**:
   - Open your browser to `http://localhost:8501`

### Option 2: Local Development

1. **Install UV** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Install dependencies**:
   ```bash
   make install
   # Or with dev dependencies:
   make dev-install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys:
   # - OPENAI_API_KEY
   # - SERPER_API_KEY
   # - PUSHOVER_USER (optional)
   # - PUSHOVER_TOKEN (optional)
   ```

4. **Run the Streamlit app**:
   ```bash
   make run
   # Or directly:
   streamlit run src/stock_picker_agent/app.py
   ```

5. **Run from command line**:
   ```bash
   python -m stock_picker_agent.main Technology
   ```

## Environment Variables

Create a `.env` file in the root directory with the following variables:

### Required

- `OPENAI_API_KEY`: Your OpenAI API key for LLM access
- `SERPER_API_KEY`: Your Serper API key for web search

### Optional

- `PUSHOVER_USER`: Pushover user key for push notifications
- `PUSHOVER_TOKEN`: Pushover token for push notifications
- `DEFAULT_SECTOR`: Default sector to analyze (default: "Technology")
- `STREAMLIT_PORT`: Port for Streamlit app (default: 8501)

## Project Structure

```
stock-picker-agent/
├── src/
│   └── stock_picker_agent/
│       ├── __init__.py
│       ├── app.py              # Streamlit UI
│       ├── main.py              # CLI entry point
│       ├── crew.py              # CrewAI crew definition
│       ├── config/
│       │   ├── agents.yaml      # Agent configurations
│       │   └── tasks.yaml       # Task configurations
│       └── tools/
│           ├── __init__.py
│           └── push_tool.py     # Push notification tool
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures
│   ├── test_crew.py             # Crew tests
│   ├── test_push_tool.py        # Tool tests
│   ├── test_main.py             # Main module tests
│   └── test_integration.py      # Integration tests
├── data/
│   └── knowledge/               # Knowledge base files
├── output/                      # Generated output files
├── memory/                      # Agent memory storage
├── scripts/                     # Utility scripts
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── pytest.ini
├── Makefile
└── README.md
```

## Usage

### Using the Streamlit UI

1. Start the application (see Quick Start)
2. Open the web interface at `http://localhost:8501`
3. Enter a sector to analyze (e.g., "Technology", "Healthcare", "Finance")
4. Click "Start Analysis"
5. Wait for the agents to complete their analysis
6. View the results and generated reports

### Using the Command Line

```bash
# Run with default sector (Technology)
python -m stock_picker_agent.main

# Run with custom sector
python -m stock_picker_agent.main Healthcare

# Run with custom directories
python -m stock_picker_agent.main Technology --memory-dir ./custom_memory --output-dir ./custom_output
```

## Development

### Running Tests

```bash
# Run all tests
make test

# Run with coverage
make test-cov

# Run specific test file
pytest tests/test_crew.py

# Run with markers
pytest -m unit
pytest -m integration
```

### Code Quality

```bash
# Format code
make format

# Lint code
make lint
```

### Docker Commands

```bash
# Build Docker image
make docker-build

# Start container
make docker-up

# Stop container
make docker-down

# View logs
make docker-logs

# Run tests in container
make docker-test

# Open shell in container
make docker-shell
```

## Testing

The project includes comprehensive tests:

- **Unit Tests**: Test individual components (agents, tools, models)
- **Integration Tests**: Test full workflows and interactions
- **Test Coverage**: Aim for high coverage of core functionality

Run tests with:
```bash
pytest
```

## Configuration

### Agent Configuration

Edit `src/stock_picker_agent/config/agents.yaml` to customize agent roles, goals, and backstories.

### Task Configuration

Edit `src/stock_picker_agent/config/tasks.yaml` to customize task descriptions and expected outputs.

## Memory System

The agent uses three types of memory:

1. **Long-term Memory**: Persistent storage across sessions (SQLite)
2. **Short-term Memory**: Current context using RAG
3. **Entity Memory**: Tracks key information about entities

Memory is stored in the `memory/` directory by default.

## Output Files

The agent generates several output files:

- `trending_companies.json`: List of trending companies found
- `research_report.json`: Detailed research on each company
- `decision.md`: Final decision and rationale

Output files are saved in the `output/` directory by default.

## Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure all required API keys are set in `.env`
2. **Memory Errors**: Check that the memory directory is writable
3. **Docker Issues**: Ensure Docker is running and ports are available
4. **Import Errors**: Make sure dependencies are installed with `make install`

### Debug Mode

Run with verbose logging:
```bash
# Set environment variable
export CREWAI_VERBOSE=true

# Or in .env
CREWAI_VERBOSE=true
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

[Add your license here]

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the documentation
- Review the test files for usage examples

## Acknowledgments

Built with:
- [CrewAI](https://crewai.com) - Multi-agent framework
- [Streamlit](https://streamlit.io) - Web UI framework
- [UV](https://docs.astral.sh/uv/) - Fast Python package manager
- [OpenAI](https://openai.com) - LLM provider
- [Serper](https://serper.dev) - Search API