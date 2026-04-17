# GitHub Actions Integration Guide

## Overview

This guide shows how to integrate Terraform Agentic Cost Analysis into your GitHub Actions CI/CD pipeline.

## Prerequisites

- GitHub repository with Terraform code
- API key from your chosen LLM provider (Claude, GPT, or Gemini)

## Setup Steps

### Step 1: Create GitHub Secret

1. Go to Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Create secrets for your LLM provider:

   For Claude:
   - Name: `CLAUDE_API_KEY`
   - Value: Your Claude API key

   For GPT:
   - Name: `GPT_API_KEY`
   - Value: Your OpenAI API key

   For Gemini:
   - Name: `GEMINI_API_KEY`
   - Value: Your Google API key

### Step 2: Add Workflow File

The workflow file is already included at `.github/workflows/terraform-analysis.yml`

You can customize it by editing the file.

### Step 3: Trigger Workflow

The workflow automatically runs on:
- Push to `main` or `develop` branches when `.tf` files change
- Pull requests to `main` or `develop` branches when `.tf` files change

You can also manually trigger it from the Actions tab.

## Workflow Features

### Automated Checks

1. **Terraform Format Validation**
   ```
   terraform fmt -check -recursive
   ```

2. **Terraform Syntax Validation**
   ```
   terraform validate
   ```

3. **AI-Powered Analysis**
   - Cost estimation
   - Security review
   - Best practices check

### Pull Request Comments

The workflow automatically comments on pull requests with:
- Validation results (errors/warnings count)
- Estimated monthly cost
- Top cost optimization suggestions

Example comment:
```
## 📊 Terraform Analysis Report

### Validation
- ❌ Errors: 2
- ⚠️ Warnings: 5

### Cost Estimation
- 💰 Estimated Monthly: $1,250.50
- 📅 Estimated Annual: $15,006.00

### AI Recommendations
**Cost Optimization Suggestions:**
- Use t3.micro instances instead of t3.small for development
- Enable S3 lifecycle policies for old objects
- Right-size RDS instance allocation
...
```

### Artifacts

Analysis reports are saved as build artifacts for future reference:
- `terraform-analysis-report` - Contains `terraform_analysis_report.json`

## Customization

### Change Analysis Provider

Edit `.github/workflows/terraform-analysis.yml`:

```yaml
- name: Run Terraform Analyzer
  env:
    CLAUDE_API_KEY: ${{ secrets.CLAUDE_API_KEY }}
  run: |
    python -m terraform_analyzer.cli analyze . --provider claude
```

Change `claude` to `gpt` or `gemini`.

### Set Cloud Provider

```yaml
- name: Run Terraform Analyzer
  run: |
    python -m terraform_analyzer.cli analyze . --cloud aws
```

Options: `aws`, `azure`, `gcp`, `oci`

### Modify Trigger Conditions

Change when the workflow runs by editing the `on` section:

```yaml
on:
  push:
    branches:
      - main
    paths:
      - '**.tf'  # Only run when .tf files change
  pull_request:
    branches:
      - main
```

### Disable PR Comments

Remove the "Comment PR with Analysis" step if not needed.

## Monitoring and Reporting

### View Reports

1. Go to Actions tab in your GitHub repository
2. Click on the workflow run
3. Expand "Artifacts" section
4. Download `terraform-analysis-report`

### Access Report Data

The report is JSON formatted:

```json
{
  "status": "success",
  "cloud_provider": "aws",
  "validation": {
    "valid": false,
    "errors": [...],
    "warnings": [...]
  },
  "cost_analysis": {
    "estimated_monthly_cost": 1250.50,
    "breakdown": [...]
  },
  "ai_recommendations": {
    "cost_optimization_suggestions": [...],
    "security_review": "...",
    ...
  }
}
```

## Troubleshooting

### Workflow Fails - API Key Not Found

**Error:** `Error: API key not found. Set CLAUDE_API_KEY environment variable`

**Solution:** Verify the secret is set correctly:
1. Go to Settings → Secrets
2. Check that the secret name matches the environment variable in the workflow

### Report Shows No Resources

**Possible Causes:**
- Terraform files not in the expected path
- Files don't have `.tf` extension
- Path filter in workflow preventing detection

**Solution:** Check the `paths` filter in workflow configuration.

### High Cost Estimates

The tool uses average AWS/Azure/GCP/OCI pricing. Actual costs may vary based on:
- Your region
- On-demand vs reserved instances
- Data transfer costs
- Additional charges

Review the cost breakdown and recommendations for accuracy.

## Advanced Usage

### Run on Demand

```yaml
on:
  workflow_dispatch:
    inputs:
      cloud_provider:
        description: 'Cloud provider'
        required: true
        default: 'aws'
        type: choice
        options:
          - aws
          - azure
          - gcp
          - oci
```

### Generate HTML Report

Add step to convert JSON to HTML:

```yaml
- name: Generate HTML Report
  run: |
    python scripts/json_to_html.py terraform_analysis_report.json report.html
```

### Send to External Service

Post results to Slack, email, or other services:

```yaml
- name: Send Slack Notification
  uses: slackapi/slack-github-action@v1
  with:
    payload: ${{ steps.analysis.outputs.report }}
  env:
    SLACK_BOT_TOKEN: ${{ secrets.SLACK_BOT_TOKEN }}
```

## Best Practices

1. **Regular Analysis**: Run analysis on all pull requests
2. **Monitor Costs**: Review trends in estimated costs
3. **Act on Recommendations**: Implement AI suggestions for cost savings
4. **Version Control**: Keep pipeline configuration in git
5. **Security**: Never commit API keys - always use GitHub Secrets
