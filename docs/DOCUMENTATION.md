# Terraform Agentic Cost Analysis - Comprehensive Documentation

## Table of Contents

1. [Installation](INSTALLATION.md)
2. [Quick Start](#quick-start)
3. [Features](#features)
4. [Architecture](#architecture)
5. [Configuration](#configuration)
6. [CI/CD Integration](#cicd-integration)
7. [Cost Analysis Details](#cost-analysis-details)
8. [Security Considerations](#security-considerations)
9. [Troubleshooting](#troubleshooting)
10. [Contributing](#contributing)

## Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis

# Install dependencies
pip install -r requirements.txt

# Set API key
export CLAUDE_API_KEY="your-api-key"

# Run analysis
python -m terraform_analyzer.cli analyze ./terraform
```

### Basic Usage

```bash
# Analyze Terraform files
terraform-analyzer analyze ./terraform --provider claude --cloud aws

# View report
cat terraform_analysis_report.json | python -m json.tool
```

## Features

### 1. Terraform Code Validation
- ✅ Security checks (hardcoded secrets, public access)
- ✅ Best practices validation
- ✅ Syntax error detection
- ✅ Cloud-specific validations (AWS, Azure, GCP, OCI)

### 2. Cost Estimation
- 💰 Monthly/annual cost prediction
- 📊 Per-resource cost breakdown
- 🎯 Cost confidence rating
- 📈 Detailed pricing analysis

### 3. AI-Powered Recommendations
- 🔍 Security review using LLM
- 💡 Cost optimization suggestions
- ⚡ Performance recommendations
- 📋 Code quality analysis

### 4. Multi-Cloud Support
- ☁️ Amazon Web Services (AWS)
- ☁️ Microsoft Azure
- ☁️ Google Cloud Platform (GCP)
- ☁️ Oracle Cloud Infrastructure (OCI)

### 5. LLM Integration
- 🤖 Claude (Anthropic) - Recommended
- 🤖 GPT (OpenAI)
- 🤖 Gemini (Google)

### 6. CI/CD Integration
- ✅ GitHub Actions support
- ✅ Azure DevOps support
- 📦 Docker support
- 📊 Automated reporting

## Architecture

### Components

```
terraform_analyzer/
├── __init__.py              # Package initialization
├── analyzer.py              # Main analyzer orchestrator
├── terraform_parser.py      # HCL parsing engine
├── validators.py            # Validation rules
├── cost_estimator.py        # Cost calculation engine
├── llm_handler.py           # LLM provider integration
└── cli.py                   # Command-line interface
```

### Data Flow

```
Terraform Files
    ↓
Parser (extract resources)
    ↓
Validator (check security/best practices)
    ↓
Cost Estimator (calculate costs)
    ↓
LLM Handler (AI analysis)
    ↓
Report Generation
```

## Configuration

### Environment Variables

```bash
# Required: LLM Provider API Key
export CLAUDE_API_KEY="sk-ant-..."        # For Claude
export GPT_API_KEY="sk-..."               # For GPT
export GEMINI_API_KEY="AIza..."           # For Gemini

# Optional
export TF_ANALYZER_PROVIDER="claude"      # Default provider
export TF_ANALYZER_CLOUD="aws"            # Default cloud
```

### Python API

```python
from terraform_analyzer import TerraformAnalyzer

# Initialize with Claude
analyzer = TerraformAnalyzer(
    llm_provider="claude",
    api_key="your-api-key"
)

# Analyze directory
results = analyzer.analyze_directory(
    tf_directory="./terraform",
    cloud_provider="aws"
)

# Analyze single file
results = analyzer.analyze_file(
    tf_file="main.tf",
    cloud_provider="azure"
)

# Access results
print(f"Monthly cost: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Errors: {len(results['validation']['errors'])}")
print(f"Recommendations: {results['ai_recommendations']}")
```

### CLI Usage

```bash
# Show help
terraform-analyzer analyze --help

# Analyze with all options
terraform-analyzer analyze . \
  --provider claude \
  --cloud aws \
  --output report.json \
  --format pretty

# Analyze without specifying cloud (auto-detect)
terraform-analyzer analyze ./terraform

# Analyze with GPT provider
terraform-analyzer analyze . --provider gpt
```

## CI/CD Integration

### GitHub Actions

See [GITHUB_ACTIONS_INTEGRATION.md](GITHUB_ACTIONS_INTEGRATION.md) for detailed setup.

**Quick setup:**
1. Add secret: `CLAUDE_API_KEY`
2. Workflow file: `.github/workflows/terraform-analysis.yml`
3. Workflow auto-runs on `.tf` file changes

**Features:**
- Automated PR comments with analysis
- Cost estimation in PRs
- Build artifacts with full reports

### Azure DevOps

See [AZURE_DEVOPS_INTEGRATION.md](AZURE_DEVOPS_INTEGRATION.md) for detailed setup.

**Quick setup:**
1. Create variable group: `terraform-analyzer-secrets`
2. Add secret variable: `CLAUDE_API_KEY`
3. Create pipeline from: `.azure-pipelines/terraform-analysis.yml`

**Features:**
- Pipeline stages for validation and analysis
- Artifact storage
- Email/Slack notifications

### Docker

```dockerfile
# Build image
docker build -t terraform-analyzer .

# Run
docker run -e CLAUDE_API_KEY=sk-ant-... \
  -v /path/to/terraform:/tf \
  terraform-analyzer analyze /tf
```

## Cost Analysis Details

### Supported Resources

#### AWS
- EC2 instances (t3, m5, c5 families)
- RDS databases
- S3 storage
- EBS volumes
- Lambda functions
- DynamoDB
- ElastiCache

#### Azure
- Virtual Machines
- App Service
- MySQL/PostgreSQL
- SQL Server
- Storage accounts

#### GCP
- Compute Engine instances
- Cloud SQL
- Cloud Storage
- Cloud Run

#### OCI
- Compute instances
- Databases
- Object Storage

### Cost Calculation

Costs are calculated based on:
1. **Resource Type** - Different resources have different hourly rates
2. **Instance Type** - Specific instance sizes (t3.micro, m5.large, etc.)
3. **Usage Duration** - Monthly hours (730 hours/month)
4. **Region** - Location-based pricing (simplified)

**Formula:**
```
Monthly Cost = Hourly Rate × Instance Hours/Month
            = Hourly Rate × 730 hours
```

### Limitations

- Estimates are approximations based on average pricing
- Regional variations not fully considered
- Data transfer costs not included
- Unused resources not considered
- Reserved instance discounts not applied

**Recommendation:** Use estimated costs for planning, but validate with cloud provider calculators.

## Security Considerations

### API Key Security

1. **Never commit API keys** to version control
2. **Use environment variables** for local development
3. **Use secrets management** for CI/CD (GitHub Secrets, Azure Key Vault)
4. **Rotate keys regularly** (quarterly or as needed)
5. **Use service accounts** with minimal required permissions

### Terraform Code Analysis

The tool checks for:
- ❌ Hardcoded passwords/API keys
- ❌ Public resource access
- ❌ Unencrypted storage
- ❌ Overly permissive IAM policies

**Warning:** The analyzer should not store sensitive data. Use pipe to `/dev/null` if needed.

### Data Privacy

- Reports contain resource configuration
- Reports do NOT contain sensitive values
- Store reports securely
- Access logs should be audited

## Troubleshooting

### Common Issues

#### 1. API Key Not Found
```
Error: API key not found. Set CLAUDE_API_KEY environment variable
```

**Solution:**
```bash
export CLAUDE_API_KEY="your-key-here"
echo $CLAUDE_API_KEY  # Verify it's set
```

#### 2. No Terraform Files Found
```
Error: No Terraform files found in /path
```

**Solution:**
- Verify files have `.tf` extension
- Check path is correct
- Ensure files are readable

#### 3. Module Not Found
```
ModuleNotFoundError: No module named 'anthropic'
```

**Solution:**
```bash
pip install -r requirements.txt
```

#### 4. Timeout on Large Projects
- Large projects take longer to analyze
- Increase timeout in CI/CD settings
- Consider analyzing smaller modules separately

#### 5. High Memory Usage
- Some Terraform files may use significant RAM
- Process is single-threaded
- Monitor with `top` or Task Manager

### Debug Mode

Enable verbose output:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

analyzer = TerraformAnalyzer(llm_provider="claude")
results = analyzer.analyze_directory("./terraform")
```

## Report Output

### JSON Report Structure

```json
{
  "status": "success",
  "cloud_provider": "aws",
  "files_analyzed": 5,
  "parsed_resources": {
    "resources": [...],
    "variables": [...],
    "modules": [...],
    "providers": [...]
  },
  "validation": {
    "valid": false,
    "errors": [...],
    "warnings": [...]
  },
  "cost_analysis": {
    "estimated_monthly_cost": 1250.50,
    "estimated_annual_cost": 15006.00,
    "breakdown": [...]
  },
  "ai_recommendations": {
    "cost_optimization_suggestions": [...],
    "security_review": "...",
    "performance_recommendations": [...]
  },
  "summary": "..."
}
```

## Performance

### Benchmarks

| Operation | Time | Memory |
|-----------|------|--------|
| Parse 10 resources | ~100ms | ~5MB |
| Validate Terraform | ~200ms | ~10MB |
| Cost estimation | ~50ms | ~2MB |
| LLM analysis | 5-30s | ~50MB |
| Total analysis | 5-35s | ~70MB |

### Optimization Tips

1. Analyze module-by-module for large projects
2. Cache LLM responses when possible
3. Use lighter LLM models for faster analysis
4. Profile with large codebases to identify bottlenecks

## Contributing

We welcome contributions! Areas for help:

- [ ] Add more cost estimation data
- [ ] Improve Terraform parser
- [ ] Add more validation rules
- [ ] Support additional cloud providers
- [ ] Improve AI recommendations
- [ ] Add more tests

See CONTRIBUTING.md for guidelines.

## License

MIT License - see LICENSE file for details

## Support

- 📖 Documentation: [docs/](./docs/)
- 🐛 Issues: Open an issue on GitHub
- 💬 Discussions: GitHub Discussions
- 📧 Email: support@example.com

## Roadmap

- [ ] Web UI dashboard
- [ ] Cost tracking over time
- [ ] Terraform plan analysis (before deployment)
- [ ] Tag-based cost allocation
- [ ] Integration with Terraform Cloud
- [ ] Custom validation rules
- [ ] Multi-workspace support
- [ ] API server mode

---

**Last Updated:** 2024
**Version:** 1.0.0
