# Quick Start Guide

Get up and running with Stock Picker Agent in minutes!

## Prerequisites

- Docker and Docker Compose installed
- OpenAI API key
- Serper API key (get one at https://serper.dev)

## 5-Minute Setup

### 1. Clone and Navigate
```bash
cd stock-picker-agent
```

### 2. Set Up Environment
```bash
# Copy the template
cp env.template .env

# Edit .env and add your keys:
# OPENAI_API_KEY=sk-...
# SERPER_API_KEY=...
```

### 3. Build and Run
```bash
docker-compose up --build
```

### 4. Access the App
Open your browser to: http://localhost:8501

## Using the Application

1. **Enter a Sector**: Type a sector to analyze (e.g., "Technology", "Healthcare")
2. **Click "Start Analysis"**: The agents will work together to:
   - Find trending companies
   - Research each company
   - Select the best investment opportunity
3. **View Results**: See the analysis and download reports

## Running Tests

```bash
# In Docker
docker-compose exec stock-picker-agent pytest

# Or locally (after make install)
make test
```

## Troubleshooting

### Port Already in Use
```bash
# Change port in .env
STREAMLIT_PORT=8502
```

### API Key Errors
- Ensure `.env` file exists and has valid keys
- Check that keys are not wrapped in quotes

### Docker Build Fails
```bash
# Clean build
docker-compose down
docker-compose build --no-cache
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize agents in `src/stock_picker_agent/config/agents.yaml`
- Customize tasks in `src/stock_picker_agent/config/tasks.yaml`