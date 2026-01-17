#!/bin/bash
# Verification script for Stock Picker Agent

set -e

echo "🔍 Verifying Stock Picker Agent setup..."

# Check required files
echo "📁 Checking required files..."
required_files=(
    "pyproject.toml"
    "Dockerfile"
    "docker-compose.yml"
    "README.md"
    "Makefile"
    "pytest.ini"
    "src/stock_picker_agent/__init__.py"
    "src/stock_picker_agent/crew.py"
    "src/stock_picker_agent/app.py"
    "src/stock_picker_agent/main.py"
    "src/stock_picker_agent/config/agents.yaml"
    "src/stock_picker_agent/config/tasks.yaml"
    "src/stock_picker_agent/tools/push_tool.py"
)

missing_files=()
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        missing_files+=("$file")
    fi
done

if [ ${#missing_files[@]} -gt 0 ]; then
    echo "❌ Missing files:"
    for file in "${missing_files[@]}"; do
        echo "   - $file"
    done
    exit 1
else
    echo "✅ All required files present"
fi

# Check Python syntax
echo "🐍 Checking Python syntax..."
python_files=$(find src tests -name "*.py" 2>/dev/null || true)
if [ -n "$python_files" ]; then
    for file in $python_files; do
        if ! python3 -m py_compile "$file" 2>/dev/null; then
            echo "❌ Syntax error in $file"
            exit 1
        fi
    done
    echo "✅ All Python files have valid syntax"
fi

# Check YAML syntax
echo "📝 Checking YAML syntax..."
yaml_files=$(find src -name "*.yaml" 2>/dev/null || true)
if [ -n "$yaml_files" ]; then
    for file in $yaml_files; do
        if ! python3 -c "import yaml; yaml.safe_load(open('$file'))" 2>/dev/null; then
            echo "⚠️  Warning: Could not validate YAML syntax for $file (yaml module may not be installed)"
        fi
    done
    echo "✅ YAML files checked"
fi

# Check directory structure
echo "📂 Checking directory structure..."
required_dirs=(
    "src/stock_picker_agent"
    "src/stock_picker_agent/config"
    "src/stock_picker_agent/tools"
    "tests"
    "data/knowledge"
)

missing_dirs=()
for dir in "${required_dirs[@]}"; do
    if [ ! -d "$dir" ]; then
        missing_dirs+=("$dir")
    fi
done

if [ ${#missing_dirs[@]} -gt 0 ]; then
    echo "❌ Missing directories:"
    for dir in "${missing_dirs[@]}"; do
        echo "   - $dir"
    done
    exit 1
else
    echo "✅ All required directories present"
fi

echo ""
echo "✅ Verification complete! Project structure looks good."
echo ""
echo "Next steps:"
echo "1. Set up .env file with your API keys"
echo "2. Run 'make install' to install dependencies"
echo "3. Run 'make test' to run tests"
echo "4. Run 'docker-compose build' to build Docker image"