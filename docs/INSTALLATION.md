# Installation and Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- API key from one of the supported LLM providers (Claude, GPT, or Gemini)

## Installation Methods

### Option 1: Install from Source

```bash
# Clone the repository
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis

# Install in development mode
pip install -e .

# Install optional dependencies for development
pip install -e ".[dev]"
```

### Option 2: Install from PyPI (when published)

```bash
pip install terraform-agentic-cost-analysis
```

### Option 3: Docker Installation

```bash
# Build Docker image
docker build -t terraform-analyzer .

# Run analysis
docker run -e CLAUDE_API_KEY=your_key \
  -v /path/to/terraform:/terraform \
  terraform-analyzer analyze /terraform
```

## LLM Provider Setup

### Using Claude (Recommended)

1. Get API key from [Anthropic Console](https://console.anthropic.com)
2. Set environment variable:
   ```bash
   export CLAUDE_API_KEY="sk-ant-..."
   ```

### Using GPT (OpenAI)

1. Get API key from [OpenAI Platform](https://platform.openai.com)
2. Set environment variable:
   ```bash
   export GPT_API_KEY="sk-..."
   ```

### Using Gemini (Google)

1. Get API key from [Google AI Studio](https://aistudio.google.com)
2. Set environment variable:
   ```bash
   export GEMINI_API_KEY="AIza..."
   ```

## Quick Start

### Basic Usage

```bash
# Analyze a single Terraform file
terraform-analyzer analyze main.tf

# Analyze entire directory
terraform-analyzer analyze ./terraform --cloud aws

# Use different LLM provider
terraform-analyzer analyze . --provider gpt

# Save to custom location
terraform-analyzer analyze . --output my_report.json
```

### Python API Usage

```python
from terraform_analyzer import TerraformAnalyzer

analyzer = TerraformAnalyzer(
    llm_provider="claude",
    api_key="your-api-key"
)

results = analyzer.analyze_file("main.tf", cloud_provider="aws")

print(f"Monthly cost: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Validation errors: {len(results['validation']['errors'])}")
print(f"Recommendations: {results['ai_recommendations']['cost_optimization_suggestions']}")
```

## Configuration

### Environment Variables

```bash
# LLM Provider API Keys
export CLAUDE_API_KEY="sk-ant-..."
export GPT_API_KEY="sk-..."
export GEMINI_API_KEY="AIza..."

# Default provider (if not specified in command)
export TF_ANALYZER_PROVIDER="claude"

# Default cloud provider (aws, azure, gcp, oci)
export TF_ANALYZER_CLOUD="aws"
```

## Troubleshooting

### API Key Not Found

```
Error: API key not found. Set CLAUDE_API_KEY environment variable
```

**Solution:** Ensure the API key is properly set:
```bash
export CLAUDE_API_KEY="your_key_here"
echo $CLAUDE_API_KEY  # Verify it's set
```

### Missing Dependencies

```
ImportError: No module named 'anthropic'
```

**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### Terraform Files Not Found

**Solution:** Ensure you're pointing to the correct directory:
```bash
terraform-analyzer analyze /absolute/path/to/terraform
```

## Uninstallation

```bash
pip uninstall terraform-agentic-cost-analysis
```
