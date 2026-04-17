"""
Example: Using Terraform Analyzer in your code
"""

from terraform_analyzer import TerraformAnalyzer
import json
import os


def example_basic_analysis():
    """Basic analysis example"""
    # Initialize analyzer
    analyzer = TerraformAnalyzer(
        llm_provider="claude",
        api_key=os.getenv("CLAUDE_API_KEY")
    )

    # Analyze Terraform file
    results = analyzer.analyze_file(
        tf_file="examples/aws_example.tf",
        cloud_provider="aws"
    )

    # Print summary
    print(results["summary"])

    # Print cost analysis
    cost = results["cost_analysis"]
    print(f"\nMonthly Cost: ${cost['estimated_monthly_cost']}")
    print(f"Annual Cost: ${cost['estimated_annual_cost']}")

    # Save full report
    with open("analysis_report.json", "w") as f:
        json.dump(results, f, indent=2)


def example_directory_analysis():
    """Analyze entire directory"""
    analyzer = TerraformAnalyzer(llm_provider="claude")

    results = analyzer.analyze_directory(
        tf_directory="./terraform",
        cloud_provider="aws"
    )

    print(f"Files analyzed: {results['files_analyzed']}")
    print(f"Resources found: {results['parsed_resources']['resource_count']}")


def example_error_handling():
    """Handle errors gracefully"""
    analyzer = TerraformAnalyzer(llm_provider="claude")

    try:
        results = analyzer.analyze_file("nonexistent.tf")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except ValueError as e:
        print(f"Validation error: {e}")


def example_custom_processing():
    """Process results with custom logic"""
    analyzer = TerraformAnalyzer(llm_provider="claude")
    results = analyzer.analyze_directory("./terraform", cloud_provider="aws")

    # Find expensive resources
    expensive_resources = [
        item for item in results["cost_analysis"]["breakdown"]
        if item["estimated_monthly_cost"] > 500
    ]

    print("Expensive resources (>$500/month):")
    for item in expensive_resources:
        print(f"  - {item['resource']}: ${item['estimated_monthly_cost']}")

    # Find security issues
    security_errors = [
        e for e in results["validation"]["errors"]
        if e["type"] == "security"
    ]

    if security_errors:
        print(f"\n⚠️  {len(security_errors)} security issues found:")
        for error in security_errors:
            print(f"  - {error['message']}")


def example_multi_cloud():
    """Analyze resources across different clouds"""
    analyzer = TerraformAnalyzer(llm_provider="claude")

    clouds = ["aws", "azure", "gcp"]
    results = {}

    for cloud in clouds:
        tf_file = f"examples/{cloud}_example.tf"
        try:
            results[cloud] = analyzer.analyze_file(tf_file, cloud_provider=cloud)
        except FileNotFoundError:
            print(f"File not found: {tf_file}")

    # Summary for all clouds
    total_cost = sum(
        r["cost_analysis"]["estimated_monthly_cost"]
        for r in results.values()
    )

    print(f"Total monthly cost across all clouds: ${total_cost:.2f}")


def example_ai_recommendations():
    """Extract and use AI recommendations"""
    analyzer = TerraformAnalyzer(llm_provider="claude")
    results = analyzer.analyze_directory("./terraform")

    recommendations = results["ai_recommendations"]

    print("Cost Optimization Suggestions:")
    for i, suggestion in enumerate(recommendations["cost_optimization_suggestions"], 1):
        print(f"  {i}. {suggestion}")

    print("\nSecurity Review:")
    print(f"  {recommendations['security_review']}")

    if "estimated_savings" in recommendations:
        print(f"\nEstimated Savings: {recommendations['estimated_savings']}")


if __name__ == "__main__":
    import sys

    # Run example based on argument
    if len(sys.argv) > 1:
        example_name = sys.argv[1]

        if example_name == "basic":
            example_basic_analysis()
        elif example_name == "directory":
            example_directory_analysis()
        elif example_name == "errors":
            example_error_handling()
        elif example_name == "custom":
            example_custom_processing()
        elif example_name == "multicloud":
            example_multi_cloud()
        elif example_name == "recommendations":
            example_ai_recommendations()
        else:
            print("Unknown example. Available examples:")
            print("  - basic: Basic file analysis")
            print("  - directory: Directory analysis")
            print("  - errors: Error handling")
            print("  - custom: Custom processing")
            print("  - multicloud: Multi-cloud analysis")
            print("  - recommendations: AI recommendations")
    else:
        print("Examples for Terraform Analyzer")
        print("================================")
        print("Run with: python examples/usage_examples.py [example_name]")
        print("\nAvailable examples:")
        print("  basic - Basic file analysis")
        print("  directory - Analyze entire directory")
        print("  errors - Error handling")
        print("  custom - Custom result processing")
        print("  multicloud - Multi-cloud analysis")
        print("  recommendations - Extract AI recommendations")
