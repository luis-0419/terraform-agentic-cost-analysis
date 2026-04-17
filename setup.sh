#!/bin/bash

# Installation and setup script for Terraform Agentic Cost Analysis

set -e

echo "🚀 Setting up Terraform Agentic Cost Analysis..."

# Check Python version
PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
MIN_VERSION="3.8"

if (( $(echo "$PYTHON_VERSION < $MIN_VERSION" | bc -l) )); then
    echo "❌ Python $MIN_VERSION or higher is required. Found $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python version: $PYTHON_VERSION"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

echo "📚 Installing dependencies..."
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install -e .

# Check API key setup
echo ""
echo "🔑 API Key Setup"
echo "================================"
echo "Please set your LLM provider API key:"
echo ""
echo "For Claude (Recommended):"
echo '  export CLAUDE_API_KEY="sk-ant-..."'
echo ""
echo "For GPT:"
echo '  export GPT_API_KEY="sk-..."'
echo ""
echo "For Gemini:"
echo '  export GEMINI_API_KEY="AIza..."'
echo ""

# Test installation
echo "🧪 Testing installation..."
python -m terraform_analyzer.cli --help > /dev/null 2>&1 && \
    echo "✅ Installation successful!" || \
    echo "⚠️  Installation complete, but CLI test failed"

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Set your API key: export CLAUDE_API_KEY=\"your-key\""
echo "2. Run analysis: terraform-analyzer analyze ./terraform"
echo "3. View documentation: cat docs/DOCUMENTATION.md"
echo ""
