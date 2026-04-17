#!/usr/bin/env python3
"""
Script for verifying the complete project structure
Verify that all files have been created correctly
"""

import os
from pathlib import Path
import json


def check_project_structure():
    """Verify all project files exist"""
    
    project_root = Path(".").resolve()
    
    required_files = {
        "Core Code": [
            "terraform_analyzer/__init__.py",
            "terraform_analyzer/__main__.py",
            "terraform_analyzer/analyzer.py",
            "terraform_analyzer/terraform_parser.py",
            "terraform_analyzer/validators.py",
            "terraform_analyzer/cost_estimator.py",
            "terraform_analyzer/llm_handler.py",
            "terraform_analyzer/cli.py",
        ],
        "CI/CD": [
            ".github/workflows/terraform-analysis.yml",
            ".azure-pipelines/terraform-analysis.yml",
        ],
        "Documentation": [
            "README.md",
            "QUICKSTART.md",
            "COMO_USAR.md",
            "META.md",
            "PROYECTO_COMPLETADO.md",
            "CONTRIBUTING.md",
            "docs/DOCUMENTATION.md",
            "docs/INSTALLATION.md",
            "docs/GITHUB_ACTIONS_INTEGRATION.md",
            "docs/AZURE_DEVOPS_INTEGRATION.md",
            "docs/ARQUITECTURA.md",
            "docs/INTEGRACION_PIPELINES_GUIA_COMPLETA.md",
        ],
        "Examples": [
            "examples/aws_example.tf",
            "examples/azure_example.tf",
            "examples/gcp_example.tf",
            "examples/usage_examples.py",
        ],
        "Tests": [
            "tests/test_analyzer.py",
        ],
        "Configuration": [
            "pyproject.toml",
            "requirements.txt",
            "requirements-dev.txt",
            ".gitignore",
            "LICENSE",
            "setup.sh",
            "setup.bat",
            "Dockerfile",
            "docker-compose.yml",
        ]
    }
    
    print("\n" + "="*70)
    print("📦 TERRAFORM AGENTIC COST ANALYSIS - PROJECT VERIFICATION")
    print("="*70 + "\n")
    
    total_files = 0
    total_missing = 0
    
    for category, files in required_files.items():
        print(f"\n📁 {category}")
        print("-" * 70)
        
        category_missing = 0
        for file_path in files:
            full_path = project_root / file_path
            exists = full_path.exists()
            status = "✅" if exists else "❌"
            print(f"  {status} {file_path}")
            
            total_files += 1
            if not exists:
                category_missing += 1
                total_missing += 1
        
        if category_missing == 0:
            print(f"  ✅ All {len(files)} files present")
        else:
            print(f"  ⚠️  {category_missing}/{len(files)} files missing")
    
    print("\n" + "="*70)
    print(f"📊 SUMMARY: {total_files - total_missing}/{total_files} files present")
    print("="*70 + "\n")
    
    if total_missing == 0:
        print("✅ ¡PROYECTO COMPLETADO! Todos los archivos están presentes.\n")
        return True
    else:
        print(f"⚠️  {total_missing} archivos faltantes.\n")
        return False


def analyze_code_metrics():
    """Analyze code metrics"""
    
    print("\n" + "="*70)
    print("📊 CODE METRICS ANALYSIS")
    print("="*70 + "\n")
    
    py_files = Path("terraform_analyzer").glob("*.py")
    total_lines = 0
    file_count = 0
    
    for file_path in sorted(py_files):
        if file_path.name.startswith("__"):
            continue
        
        try:
            with open(file_path, 'r') as f:
                lines = len(f.readlines())
            total_lines += lines
            file_count += 1
            print(f"  {file_path.name:25} {lines:5} lines")
        except Exception as e:
            print(f"  ⚠️  Error reading {file_path.name}: {e}")
    
    print(f"\n  {'Total Python Code':25} {total_lines:5} lines ({file_count} files)")
    
    # Count documentation
    doc_files = Path("docs").glob("*.md")
    doc_lines = sum(len(open(f).readlines()) for f in doc_files if f.exists())
    print(f"  {'Documentation':25} {doc_lines:5} lines")
    
    print("\n" + "="*70)


def list_quick_start():
    """List quick start commands"""
    
    print("\n" + "="*70)
    print("🚀 QUICK START COMMANDS")
    print("="*70 + "\n")
    
    commands = [
        ("1. Install", "pip install -r requirements.txt"),
        ("2. Configure", 'export CLAUDE_API_KEY="sk-ant-..."'),
        ("3. Analyze", "terraform-analyzer analyze ./terraform"),
        ("4. View Report", "cat terraform_analysis_report.json | python -m json.tool"),
    ]
    
    for label, cmd in commands:
        print(f"  {label:20} {cmd}")
    
    print("\n" + "="*70)


def main():
    """Main verification script"""
    
    # Verify structure
    success = check_project_structure()
    
    # Analyze metrics
    try:
        analyze_code_metrics()
    except Exception as e:
        print(f"⚠️  Could not analyze metrics: {e}\n")
    
    # List quick start
    list_quick_start()
    
    print("\n📚 DOCUMENTATION LINKS")
    print("="*70)
    docs = [
        ("README.md", "Project overview"),
        ("QUICKSTART.md", "Get started in 5 minutes"),
        ("COMO_USAR.md", "Guide in Spanish"),
        ("META.md", "Executive summary"),
        ("docs/DOCUMENTATION.md", "Complete reference"),
        ("docs/GITHUB_ACTIONS_INTEGRATION.md", "GitHub Actions setup"),
        ("docs/AZURE_DEVOPS_INTEGRATION.md", "Azure DevOps setup"),
    ]
    
    for doc, desc in docs:
        print(f"  📖 {doc:45} - {desc}")
    
    print("\n" + "="*70)
    print("✨ PROJECT READY TO USE! ✨")
    print("="*70 + "\n")
    
    if success:
        print("Next steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Set your API key: export CLAUDE_API_KEY='your-key'")
        print("  3. Read QUICKSTART.md for quick setup")
        print("  4. Run analysis: terraform-analyzer analyze ./terraform\n")
    
    return success


if __name__ == "__main__":
    import sys
    success = main()
    sys.exit(0 if success else 1)
