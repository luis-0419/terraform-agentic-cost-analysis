# 🤖 Terraform Agentic Cost Analysis

**AI-Powered Terraform Validation and Cost Estimation Tool**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Beta-yellow)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen)

An intelligent agent powered by Claude, GPT, or Gemini that analyzes your Terraform code, validates best practices, estimates cloud costs, and provides AI-driven optimization recommendations. Perfect for integrating into CI/CD pipelines.

## ✨ Key Features

- **🔍 Smart Code Analysis**
  - Security vulnerability detection (hardcoded secrets, public access)
  - Best practices validation
  - Cloud-specific validations (AWS, Azure, GCP, OCI)
  - Syntax error detection

- **💰 Cost Estimation**
  - Accurate monthly/annual cost predictions
  - Per-resource cost breakdown
  - Confidence rating for estimates
  - Support for all major cloud providers

- **🤖 AI-Powered Recommendations**
  - Cost optimization suggestions using Claude/GPT/Gemini
  - Security review and improvements
  - Performance recommendations
  - Code quality analysis

- **☁️ Multi-Cloud Support**
  - Amazon Web Services (AWS)
  - Microsoft Azure
  - Google Cloud Platform (GCP)
  - Oracle Cloud Infrastructure (OCI)

- **🔌 CI/CD Integration**
  - GitHub Actions (with PR comments)
  - Azure DevOps Pipelines
  - Docker support
  - Automated reporting

## 🚀 Quick Start

### 1. Installation

```bash
# Clone repository
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis

# Install dependencies
pip install -r requirements.txt

# Install package (optional)
pip install -e .
```

### 2. Set Up API Key

Choose your LLM provider:

**Claude (Recommended):**
```bash
export CLAUDE_API_KEY="sk-ant-..."
```

**GPT (OpenAI):**
```bash
export GPT_API_KEY="sk-..."
```

**Gemini (Google):**
```bash
export GEMINI_API_KEY="AIza..."
```

Get API keys from:
- Claude: https://console.anthropic.com
- GPT: https://platform.openai.com
- Gemini: https://aistudio.google.com

### 3. Run Analysis

```bash
# Analyze Terraform files
python -m terraform_analyzer.cli analyze ./terraform

# Or use the installed command
terraform-analyzer analyze ./terraform
```

### 4. View Results

Results are saved to `terraform_analysis_report.json`:

```bash
cat terraform_analysis_report.json | python -m json.tool
```

## 📋 Usage Examples

### Command Line

```bash
# Analyze directory
terraform-analyzer analyze ./terraform --cloud aws

# Analyze single file
terraform-analyzer analyze main.tf --provider claude

# Custom output path
terraform-analyzer analyze . --output my_report.json

# Use GPT instead of Claude
terraform-analyzer analyze . --provider gpt

# Format output as pretty JSON
terraform-analyzer analyze . --format pretty
```

### Python API

```python
from terraform_analyzer import TerraformAnalyzer

# Initialize analyzer
analyzer = TerraformAnalyzer(
    llm_provider="claude",
    api_key="your-api-key"
)

# Analyze directory
results = analyzer.analyze_directory(
    tf_directory="./terraform",
    cloud_provider="aws"
)

# View results
print(f"Monthly Cost: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Errors Found: {len(results['validation']['errors'])}")
print(f"Recommendations: {results['ai_recommendations']['cost_optimization_suggestions']}")

# Save report
import json
with open("report.json", "w") as f:
    json.dump(results, f, indent=2)
```

## 🔄 CI/CD Integration

### GitHub Actions

1. **Add API Key Secret**
   - Go to Settings → Secrets and variables → Actions
   - Create secret: `CLAUDE_API_KEY`

2. **Workflow Runs Automatically**
   - On push to `main` when `.tf` files change
   - On pull requests to `main`
   - Comments on PRs with cost estimates

See [docs/GITHUB_ACTIONS_INTEGRATION.md](docs/GITHUB_ACTIONS_INTEGRATION.md) for full setup.

### Azure DevOps

1. **Create Variable Group**
   - Go to Pipelines → Library
   - Create group: `terraform-analyzer-secrets`
   - Add secret: `CLAUDE_API_KEY`

2. **Create Pipeline**
   - Select `.azure-pipelines/terraform-analysis.yml`
   - Save and run

See [docs/AZURE_DEVOPS_INTEGRATION.md](docs/AZURE_DEVOPS_INTEGRATION.md) for full setup.

## 📊 Analysis Report Example

```json
{
  "status": "success",
  "cloud_provider": "aws",
  "summary": "📋 VALIDATION: 2 errors, 5 warnings\n💰 ESTIMATED MONTHLY COST: $1250.50\n💡 RECOMMENDATIONS: 8 suggestions",
  "validation": {
    "valid": false,
    "errors": [
      {
        "type": "security",
        "severity": "error",
        "message": "Hardcoded secrets detected"
      }
    ],
    "warnings": [...]
  },
  "cost_analysis": {
    "total_resources": 12,
    "estimated_monthly_cost": 1250.50,
    "estimated_annual_cost": 15006.00,
    "breakdown": [
      {
        "resource": "aws_instance.web_server",
        "estimated_monthly_cost": 150.00
      },
      {
        "resource": "aws_db_instance.main",
        "estimated_monthly_cost": 580.00
      }
    ]
  },
  "ai_recommendations": {
    "code_quality_analysis": "...",
    "cost_optimization_suggestions": [
      "Consider using AWS Reserved Instances for 30% savings",
      "Implement S3 lifecycle policies for cost optimization",
      "Use t3.micro instead of t3.small for development"
    ],
    "security_review": "...",
    "performance_recommendations": [...]
  }
}
```

## 📁 Project Structure

```
terraform-agentic-cost-analysis/
├── terraform_analyzer/           # Main package
│   ├── __init__.py
│   ├── analyzer.py              # Main orchestrator
│   ├── terraform_parser.py      # HCL parser
│   ├── validators.py            # Validation rules
│   ├── cost_estimator.py        # Cost calculation
│   ├── llm_handler.py           # LLM integration
│   └── cli.py                   # CLI interface
├── .github/workflows/
│   └── terraform-analysis.yml   # GitHub Actions workflow
├── .azure-pipelines/
│   └── terraform-analysis.yml   # Azure DevOps pipeline
├── examples/
│   ├── aws_example.tf           # AWS Terraform example
│   ├── azure_example.tf         # Azure example
│   └── gcp_example.tf           # GCP example
├── docs/
│   ├── INSTALLATION.md          # Installation guide
│   ├── DOCUMENTATION.md         # Full documentation
│   ├── GITHUB_ACTIONS_INTEGRATION.md
│   └── AZURE_DEVOPS_INTEGRATION.md
├── tests/                       # Test suite (coming soon)
├── requirements.txt             # Python dependencies
├── pyproject.toml              # Package configuration
└── README.md                    # This file
```

## 🔧 Configuration

### Environment Variables

```bash
# Required: LLM Provider API Key
export CLAUDE_API_KEY="sk-ant-..."        # For Claude

# Optional
export TF_ANALYZER_PROVIDER="claude"      # Default provider
export TF_ANALYZER_CLOUD="aws"            # Default cloud
```

### Supported Cloud Providers

- `aws` - Amazon Web Services
- `azure` - Microsoft Azure
- `gcp` - Google Cloud Platform
- `oci` - Oracle Cloud Infrastructure

### Supported LLM Providers

- `claude` - Anthropic Claude (recommended)
- `gpt` - OpenAI GPT-4
- `gemini` - Google Gemini Pro

## 📚 Documentation

- **[Installation Guide](docs/INSTALLATION.md)** - Detailed setup instructions
- **[Full Documentation](docs/DOCUMENTATION.md)** - Complete reference
- **[GitHub Actions Integration](docs/GITHUB_ACTIONS_INTEGRATION.md)** - CI/CD setup
- **[Azure DevOps Integration](docs/AZURE_DEVOPS_INTEGRATION.md)** - Pipeline setup

## 🚨 Security Notes

⚠️ **Important Security Practices:**

1. **Never commit API keys** - Use environment variables or secrets management
2. **Use GitHub Secrets/Azure Key Vault** for CI/CD pipelines
3. **Rotate API keys regularly** - At least quarterly
4. **Restrict API key permissions** - Use service accounts with minimal scope
5. **Audit access logs** - Monitor who accesses the reports
6. **Keep dependencies updated** - Run `pip install --upgrade` regularly

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Additional validation rules
- [ ] Enhanced cost estimation
- [ ] More cloud provider support
- [ ] Web UI dashboard
- [ ] Terraform plan analysis
- [ ] Custom rules engine

## 📝 License

MIT License - See [LICENSE](LICENSE) file for details

## 🐛 Troubleshooting

### API Key Not Found
```bash
# Verify key is set
echo $CLAUDE_API_KEY

# If empty, set it
export CLAUDE_API_KEY="your-key-here"
```

### Package Import Error
```bash
# Reinstall in development mode
pip install -e .

# Or install dependencies
pip install -r requirements.txt
```

### No Terraform Files Found
- Ensure files have `.tf` extension
- Check directory path is correct
- Verify files are readable

### Timeout on Large Projects
- Large Terraform projects take longer to analyze
- Increase timeout in CI/CD settings
- Consider analyzing modules separately

## 📞 Support & Community

- 📖 **Documentation**: See [docs/](docs/) directory
- 🐛 **Report Issues**: GitHub Issues
- 💬 **Discussions**: GitHub Discussions
- 🔗 **Links**:
  - [Claude API Docs](https://docs.anthropic.com)
  - [OpenAI API Docs](https://platform.openai.com/docs)
  - [Google Gemini Docs](https://ai.google.dev/docs)
  - [Terraform Docs](https://www.terraform.io/docs)

## 🗺️ Roadmap

- [ ] Web UI Dashboard
- [ ] Cost tracking over time
- [ ] Terraform plan preview (before deployment)
- [ ] Custom validation rules engine
- [ ] Integration with Terraform Cloud/Enterprise
- [ ] Slack/Teams notifications
- [ ] Multi-workspace support
- [ ] REST API server mode

## ⭐ Show Your Support

If this project helps you save money on cloud costs, please consider:
- ⭐ Starring this repository
- 🐛 Reporting issues
- 💡 Suggesting improvements
- 📢 Sharing with your team

## 📄 Changelog

### Version 1.0.0 (Current)
- Initial release
- Support for AWS, Azure, GCP, OCI
- Claude, GPT, Gemini integration
- GitHub Actions support
- Azure DevOps support
- Comprehensive documentation

---

**Made with ❤️ by the Terraform AI Team**

**Start optimizing your cloud costs today!** 🚀
