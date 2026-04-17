"""
Main Terraform Analyzer that orchestrates validation and cost analysis
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Any, Tuple
import subprocess
import os

from .terraform_parser import TerraformParser
from .validators import TerraformValidator
from .cost_estimator import CostEstimator
from .llm_handler import LLMHandler


class TerraformAnalyzer:
    """Main analyzer class for Terraform code"""

    def __init__(self, llm_provider: str = "claude", api_key: str = None):
        """
        Initialize the Terraform Analyzer

        Args:
            llm_provider: "claude", "gpt", or "gemini"
            api_key: API key for the LLM provider
        """
        self.llm_provider = llm_provider
        self.llm_handler = LLMHandler(provider=llm_provider, api_key=api_key)
        self.validator = TerraformValidator()
        self.cost_estimator = CostEstimator()
        self.parser = TerraformParser()

    def analyze_directory(self, tf_directory: str, cloud_provider: str = None) -> Dict[str, Any]:
        """
        Analyze all Terraform files in a directory

        Args:
            tf_directory: Path to directory containing Terraform files
            cloud_provider: Cloud provider (aws, azure, gcp, oci) - auto-detect if None

        Returns:
            Analysis results dictionary
        """
        tf_path = Path(tf_directory)

        if not tf_path.exists():
            raise ValueError(f"Directory not found: {tf_directory}")

        # Find all .tf files
        tf_files = list(tf_path.rglob("*.tf"))

        if not tf_files:
            raise ValueError(f"No Terraform files found in {tf_directory}")

        # Read and parse all files
        all_content = ""
        file_contents = {}

        for tf_file in tf_files:
            with open(tf_file, "r") as f:
                content = f.read()
                file_contents[str(tf_file)] = content
                all_content += f"\n\n# File: {tf_file}\n{content}"

        # Auto-detect cloud provider if not specified
        if not cloud_provider:
            cloud_provider = self._detect_cloud_provider(all_content)

        # Parse Terraform code
        parsed_resources = self.parser.parse(all_content)

        # Validate Terraform code
        validation_results = self.validator.validate(all_content, cloud_provider)

        # Estimate costs
        cost_analysis = self.cost_estimator.estimate_costs(
            parsed_resources, cloud_provider
        )

        # Get AI analysis and recommendations
        ai_analysis = self.llm_handler.analyze_and_recommend(
            terraform_code=all_content,
            validation_results=validation_results,
            cost_analysis=cost_analysis,
            cloud_provider=cloud_provider
        )

        return {
            "status": "success",
            "cloud_provider": cloud_provider,
            "files_analyzed": len(tf_files),
            "parsed_resources": parsed_resources,
            "validation": validation_results,
            "cost_analysis": cost_analysis,
            "ai_recommendations": ai_analysis,
            "summary": self._generate_summary(
                validation_results,
                cost_analysis,
                ai_analysis
            )
        }

    def analyze_file(self, tf_file: str, cloud_provider: str = None) -> Dict[str, Any]:
        """
        Analyze a single Terraform file

        Args:
            tf_file: Path to the Terraform file
            cloud_provider: Cloud provider (aws, azure, gcp, oci)

        Returns:
            Analysis results dictionary
        """
        file_path = Path(tf_file)

        if not file_path.exists():
            raise ValueError(f"File not found: {tf_file}")

        with open(file_path, "r") as f:
            content = f.read()

        # Auto-detect cloud provider if not specified
        if not cloud_provider:
            cloud_provider = self._detect_cloud_provider(content)

        # Parse Terraform code
        parsed_resources = self.parser.parse(content)

        # Validate Terraform code
        validation_results = self.validator.validate(content, cloud_provider)

        # Estimate costs
        cost_analysis = self.cost_estimator.estimate_costs(
            parsed_resources, cloud_provider
        )

        # Get AI analysis
        ai_analysis = self.llm_handler.analyze_and_recommend(
            terraform_code=content,
            validation_results=validation_results,
            cost_analysis=cost_analysis,
            cloud_provider=cloud_provider
        )

        return {
            "status": "success",
            "file": str(tf_file),
            "cloud_provider": cloud_provider,
            "parsed_resources": parsed_resources,
            "validation": validation_results,
            "cost_analysis": cost_analysis,
            "ai_recommendations": ai_analysis,
            "summary": self._generate_summary(
                validation_results,
                cost_analysis,
                ai_analysis
            )
        }

    def _detect_cloud_provider(self, terraform_code: str) -> str:
        """Detect cloud provider from Terraform code"""
        if "aws_" in terraform_code.lower():
            return "aws"
        elif "azurerm_" in terraform_code.lower():
            return "azure"
        elif "google_" in terraform_code.lower():
            return "gcp"
        elif "oci_" in terraform_code.lower():
            return "oci"
        else:
            return "unknown"

    def _generate_summary(
        self,
        validation_results: Dict,
        cost_analysis: Dict,
        ai_analysis: Dict
    ) -> str:
        """Generate a human-readable summary"""
        summary = []

        # Validation summary
        errors = validation_results.get("errors", [])
        warnings = validation_results.get("warnings", [])
        summary.append(f"📋 VALIDATION: {len(errors)} errors, {len(warnings)} warnings")

        # Cost summary
        estimated_cost = cost_analysis.get("estimated_monthly_cost", 0)
        summary.append(f"💰 ESTIMATED MONTHLY COST: ${estimated_cost:.2f}")

        # AI recommendations count
        recommendations = ai_analysis.get("cost_optimization_suggestions", [])
        summary.append(f"💡 RECOMMENDATIONS: {len(recommendations)} suggestions")

        return "\n".join(summary)


def main():
    """CLI entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="Terraform Agentic Cost Analysis")
    parser.add_argument("path", help="Path to Terraform file or directory")
    parser.add_argument(
        "--provider",
        choices=["claude", "gpt", "gemini"],
        default="claude",
        help="LLM provider to use"
    )
    parser.add_argument(
        "--cloud",
        choices=["aws", "azure", "gcp", "oci"],
        help="Cloud provider (auto-detected if not specified)"
    )
    parser.add_argument(
        "--output",
        default="report.json",
        help="Output report file (JSON)"
    )

    args = parser.parse_args()

    # Get API key from environment
    api_key = os.getenv(f"{args.provider.upper()}_API_KEY")

    if not api_key:
        print(f"Error: {args.provider.upper()}_API_KEY environment variable not set")
        exit(1)

    analyzer = TerraformAnalyzer(llm_provider=args.provider, api_key=api_key)

    try:
        # Check if path is file or directory
        path = Path(args.path)
        if path.is_file():
            results = analyzer.analyze_file(args.path, cloud_provider=args.cloud)
        else:
            results = analyzer.analyze_directory(args.path, cloud_provider=args.cloud)

        # Print summary
        print("\n" + "="*60)
        print(results["summary"])
        print("="*60 + "\n")

        # Save report
        with open(args.output, "w") as f:
            json.dump(results, f, indent=2)

        print(f"✅ Report saved to {args.output}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        exit(1)


if __name__ == "__main__":
    main()
