# Azure DevOps Pipeline Integration Guide

## Overview

This guide explains how to integrate Terraform Agentic Cost Analysis into your Azure DevOps CI/CD pipelines.

## Prerequisites

- Azure DevOps project
- API key from your chosen LLM provider
- Repository connected to Azure DevOps

## Setup Steps

### Step 1: Store API Key as Secret

1. Navigate to Pipelines → Library
2. Click "+ Variable group"
3. Name it `terraform-analyzer-secrets`
4. Create variables:

   For Claude:
   - Name: `CLAUDE_API_KEY`
   - Value: Your Claude API key
   - Enable "Keep this value secret" ✓

   For GPT:
   - Name: `GPT_API_KEY`
   - Value: Your OpenAI API key
   - Enable "Keep this value secret" ✓

   For Gemini:
   - Name: `GEMINI_API_KEY`
   - Value: Your Google API key
   - Enable "Keep this value secret" ✓

### Step 2: Create Pipeline

The pipeline file is already included at `.azure-pipelines/terraform-analysis.yml`

To create the pipeline:

1. Go to Pipelines → New pipeline
2. Select "Azure Repos Git"
3. Select your repository
4. Choose "Existing Azure Pipelines YAML"
5. Select `.azure-pipelines/terraform-analysis.yml`
6. Click "Save and run"

### Step 3: Link Variable Group

In the pipeline YAML, ensure the variable group is linked:

```yaml
variables:
  - group: terraform-analyzer-secrets
```

## Pipeline Stages

### Stage 1: Setup
- Install Python
- Install dependencies
- Install Terraform

### Stage 2: Validation
- Check Terraform formatting
- Validate Terraform configuration
- Check for syntax errors

### Stage 3: Analysis
- Run Terraform analysis
- Upload report artifact
- Print analysis summary

## Trigger Configuration

The pipeline runs on:
- Push to `main` or `develop` branches when `.tf` files change
- Pull requests to `main` or `develop` branches when `.tf` files change

### Modify Triggers

Edit `.azure-pipelines/terraform-analysis.yml`:

```yaml
trigger:
  branches:
    include:
      - main
      - develop
  paths:
    include:
      - 'terraform/**'
      - '**.tf'
```

## Variables

Key variables you can customize:

```yaml
variables:
  pythonVersion: '3.11'      # Change Python version
  terraformVersion: '1.5.0'  # Change Terraform version
```

## Access Reports

### View Report in Build

1. Go to Pipelines → Select your pipeline run
2. Go to "Published" tab
3. Download `terraform-analysis-report` artifact
4. View `terraform_analysis_report.json`

### Parse Report Output

The pipeline prints key metrics during execution:

```
##[section]Terraform Analysis Results
##[group]Validation
Errors: 2
Warnings: 5
##[endgroup]

##[group]Cost Analysis
Monthly Cost: $1,250.50
Annual Cost: $15,006.00
##[endgroup]
```

## Customization

### Change LLM Provider

Edit `.azure-pipelines/terraform-analysis.yml`:

```yaml
- script: |
    python -m terraform_analyzer.cli analyze . --provider claude \
      --output terraform_analysis_report.json --format json
  displayName: 'Run Terraform Analysis'
  env:
    CLAUDE_API_KEY: $(CLAUDE_API_KEY)
```

Change `--provider claude` to `--provider gpt` or `--provider gemini`.

### Add Email/Slack Notifications

Add notification task to pipeline:

```yaml
- task: SendEmail@0
  inputs:
    smtpConnection: 'EmailConnection'
    To: 'devops-team@company.com'
    From: 'pipeline@company.com'
    Subject: 'Terraform Analysis Report'
    Body: 'Analysis complete. Cost: $$(TOTAL_COST)'
```

### Custom Analysis Parameters

```yaml
- script: |
    python -m terraform_analyzer.cli analyze . \
      --provider claude \
      --cloud aws \
      --output custom_report.json
```

## Monitoring

### Create Alerts

Monitor pipeline runs and set up alerts:

1. Go to Pipelines settings
2. Create notifications for:
   - Failing runs
   - Large cost increases
   - New security issues

### Track Cost Trends

Create Power BI dashboard from JSON reports:

```yaml
- task: PowerBIActions@0
  inputs:
    datasetId: 'dataset-id'
    reportId: 'report-id'
    refreshType: 'OnDemand'
```

## Troubleshooting

### Pipeline Fails - Variable Group Not Found

**Error:** `The variable group 'terraform-analyzer-secrets' was not found`

**Solution:**
1. Verify variable group exists in Library
2. Grant pipeline permissions to the variable group
3. Ensure variable group is linked in YAML

### API Key Not Available

**Error:** `CLAUDE_API_KEY environment variable not set`

**Solution:**
1. Check variable is marked as "Keep this value secret"
2. Verify variable name exactly matches (case-sensitive)
3. Run pipeline manually to refresh secrets

### Python Dependency Issues

**Error:** `ModuleNotFoundError: No module named 'anthropic'`

**Solution:** Ensure `requirements.txt` is in repository root:
```bash
pip install -r requirements.txt
```

## Advanced Features

### Scheduled Analysis

Run analysis on a schedule (nightly):

```yaml
schedules:
  - cron: "0 2 * * *"
    displayName: Nightly Terraform Analysis
    branches:
      include:
        - main
```

### Manual Trigger with Parameters

```yaml
trigger: none

pr:
  branches:
    include:
      - main

stages:
  - stage: Analysis
    jobs:
      - job: AnalyzeWithCustom
        steps:
          - task: PowerShell@2
            inputs:
              targetType: inline
              script: |
                python -m terraform_analyzer.cli analyze . \
                  --provider $(LLM_PROVIDER) \
                  --cloud $(CLOUD_PROVIDER)
```

### Integration with Release Pipelines

Link build artifacts to release pipelines:

```yaml
- task: PublishBuildArtifacts@1
  inputs:
    pathToPublish: 'terraform_analysis_report.json'
    artifactName: 'terraform-report'
```

In Release pipeline:
```yaml
- task: DownloadBuildArtifacts@0
  inputs:
    artifactName: 'terraform-report'
```

## Best Practices

1. **Secure Secrets**: Always use Variable Groups with "Keep secret" enabled
2. **Test Locally**: Run analysis locally before pushing
3. **Review Reports**: Check generated reports before deployment
4. **Monitor Costs**: Track cost trends across releases
5. **Fail on Errors**: Configure pipeline to fail on critical security issues:
   ```yaml
   continueOnError: false
   ```
6. **Artifact Retention**: Set retention policy for build artifacts (30 days recommended)
7. **Approval Gates**: Add approval before production deployments based on cost analysis

## Support

For issues or questions:
1. Check troubleshooting section above
2. Review Azure DevOps documentation
3. Check pipeline logs for detailed error messages
