#!/bin/bash
# Setup script for Stock Picker Agent

set -e

echo "🚀 Setting up Stock Picker Agent..."

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "📦 Installing UV..."
    pip install uv
fi

# Install dependencies
echo "📦 Installing dependencies..."
uv pip install -e ".[dev]"

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "⚠️  Please edit .env and add your API keys!"
    else
        echo "OPENAI_API_KEY=your_key_here" > .env
        echo "SERPER_API_KEY=your_key_here" >> .env
        echo "⚠️  Please edit .env and add your API keys!"
    fi
fi

# Create directories
echo "📁 Creating directories..."
mkdir -p memory output data/knowledge

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env and add your API keys"
echo "2. Run 'make run' to start the Streamlit app"
echo "3. Or run 'docker-compose up' to use Docker"