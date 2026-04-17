"""
Command-line interface for Terraform Analyzer
"""

import sys
import argparse
import json
from pathlib import Path
from terraform_analyzer.analyzer import TerraformAnalyzer


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Terraform Agentic Cost Analysis - AI-powered Terraform validation and cost estimation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a single Terraform file
  python -m terraform_analyzer.cli analyze path/to/main.tf

  # Analyze a directory with AWS provider
  python -m terraform_analyzer.cli analyze path/to/terraform --cloud aws

  # Use GPT instead of Claude
  python -m terraform_analyzer.cli analyze path/to/tf --provider gpt

  # Save report to specific location
  python -m terraform_analyzer.cli analyze path/to/tf --output report.json
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze Terraform code")
    analyze_parser.add_argument(
        "path",
        help="Path to Terraform file or directory"
    )
    analyze_parser.add_argument(
        "--provider",
        choices=["claude", "gpt", "gemini"],
        default="claude",
        help="LLM provider to use (default: claude)"
    )
    analyze_parser.add_argument(
        "--cloud",
        choices=["aws", "azure", "gcp", "oci"],
        help="Cloud provider (auto-detected if not specified)"
    )
    analyze_parser.add_argument(
        "--output",
        default="terraform_analysis_report.json",
        help="Output report file (JSON) - default: terraform_analysis_report.json"
    )
    analyze_parser.add_argument(
        "--format",
        choices=["json", "pretty"],
        default="pretty",
        help="Output format (default: pretty)"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "analyze":
        analyze_command(args)


def analyze_command(args):
    """Execute analyze command"""
    try:
        # Validate path
        path = Path(args.path)
        if not path.exists():
            print(f"❌ Error: Path not found - {args.path}")
            sys.exit(1)

        # Initialize analyzer
        analyzer = TerraformAnalyzer(
            llm_provider=args.provider,
            api_key=None  # Will be read from environment variables
        )

        # Perform analysis
        print("\n📊 Analyzing Terraform code...")
        print(f"   Provider: {args.provider}")
        print(f"   Path: {args.path}")

        if path.is_file():
            results = analyzer.analyze_file(args.path, cloud_provider=args.cloud)
        else:
            results = analyzer.analyze_directory(args.path, cloud_provider=args.cloud)

        # Print summary
        print("\n" + "="*70)
        print(results["summary"])
        print("="*70 + "\n")

        # Print detailed analysis if pretty format
        if args.format == "pretty":
            print_detailed_report(results)

        # Save report
        with open(args.output, "w") as f:
            json.dump(results, f, indent=2)

        print(f"\n✅ Analysis complete! Report saved to: {args.output}")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


def print_detailed_report(results: dict):
    """Print detailed analysis report"""
    print("\n📋 VALIDATION RESULTS:")
    print("-" * 70)

    validation = results["validation"]
    if validation["errors"]:
        print(f"❌ ERRORS ({len(validation['errors'])}):")
        for error in validation["errors"]:
            print(f"   • {error['message']}")

    if validation["warnings"]:
        print(f"⚠️  WARNINGS ({len(validation['warnings'])}):")
        for warning in validation["warnings"]:
            print(f"   • {warning['message']}")

    print("\n💰 COST ANALYSIS:")
    print("-" * 70)
    cost = results["cost_analysis"]
    print(f"   Monthly Cost: ${cost['estimated_monthly_cost']:.2f}")
    print(f"   Annual Cost: ${cost['estimated_annual_cost']:.2f}")
    print(f"   Daily Cost: ${cost['cost_per_day']:.2f}")

    if cost["breakdown"]:
        print(f"\n   Top Resources:")
        for item in sorted(cost["breakdown"], key=lambda x: x["estimated_monthly_cost"], reverse=True)[:5]:
            print(f"   • {item['resource']}: ${item['estimated_monthly_cost']:.2f}/month")

    print("\n💡 AI RECOMMENDATIONS:")
    print("-" * 70)
    ai = results["ai_recommendations"]

    if "cost_optimization_suggestions" in ai:
        print("Cost Optimization:")
        for i, suggestion in enumerate(ai["cost_optimization_suggestions"][:5], 1):
            print(f"   {i}. {suggestion}")

    if "security_review" in ai:
        print(f"\nSecurity Review:")
        print(f"   {ai['security_review'][:200]}...")

    print("\n" + "="*70)


if __name__ == "__main__":
    main()
