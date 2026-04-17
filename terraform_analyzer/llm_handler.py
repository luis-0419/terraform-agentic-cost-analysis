"""
LLM Integration Handler for Claude, GPT, and Gemini
"""

import os
from typing import Dict, Any, Optional
import json


class LLMHandler:
    """Handle interactions with various LLM providers"""

    def __init__(self, provider: str = "claude", api_key: Optional[str] = None):
        """
        Initialize LLM handler

        Args:
            provider: LLM provider ("claude", "gpt", or "gemini")
            api_key: API key for the provider
        """
        self.provider = provider.lower()
        self.api_key = api_key or os.getenv(f"{provider.upper()}_API_KEY")

        if not self.api_key:
            raise ValueError(
                f"API key not found. Set {provider.upper()}_API_KEY environment variable"
            )

        # Initialize provider-specific client
        if self.provider == "claude":
            self._init_claude()
        elif self.provider == "gpt":
            self._init_gpt()
        elif self.provider == "gemini":
            self._init_gemini()
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    def _init_claude(self):
        """Initialize Claude (Anthropic) client"""
        try:
            import anthropic
            self.client = anthropic.Anthropic(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "anthropic package required for Claude. Install with: pip install anthropic"
            )

    def _init_gpt(self):
        """Initialize GPT (OpenAI) client"""
        try:
            import openai
            self.client = openai.OpenAI(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "openai package required for GPT. Install with: pip install openai"
            )

    def _init_gemini(self):
        """Initialize Gemini (Google) client"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            self.client = genai.GenerativeModel("gemini-pro")
        except ImportError:
            raise ImportError(
                "google-generativeai package required for Gemini. Install with: pip install google-generativeai"
            )

    def analyze_and_recommend(
        self,
        terraform_code: str,
        validation_results: Dict[str, Any],
        cost_analysis: Dict[str, Any],
        cloud_provider: str
    ) -> Dict[str, Any]:
        """
        Use LLM to analyze Terraform code and provide recommendations

        Args:
            terraform_code: Raw Terraform code
            validation_results: Validation results
            cost_analysis: Cost estimation results
            cloud_provider: Cloud provider

        Returns:
            AI analysis and recommendations
        """
        prompt = self._build_analysis_prompt(
            terraform_code,
            validation_results,
            cost_analysis,
            cloud_provider
        )

        if self.provider == "claude":
            response = self._call_claude(prompt)
        elif self.provider == "gpt":
            response = self._call_gpt(prompt)
        elif self.provider == "gemini":
            response = self._call_gemini(prompt)

        return self._parse_llm_response(response, cost_analysis)

    def _build_analysis_prompt(
        self,
        terraform_code: str,
        validation_results: Dict[str, Any],
        cost_analysis: Dict[str, Any],
        cloud_provider: str
    ) -> str:
        """Build the prompt for LLM analysis"""
        validation_summary = f"""
Validation Results:
- Errors: {len(validation_results.get('errors', []))}
- Warnings: {len(validation_results.get('warnings', []))}
- Issues:
{json.dumps(validation_results.get('errors', []), indent=2)}
{json.dumps(validation_results.get('warnings', []), indent=2)}
"""

        cost_summary = f"""
Cost Analysis:
- Estimated Monthly Cost: ${cost_analysis.get('estimated_monthly_cost', 0):.2f}
- Estimated Annual Cost: ${cost_analysis.get('estimated_annual_cost', 0):.2f}
- Cost per Day: ${cost_analysis.get('cost_per_day', 0):.2f}
- Top Resource Costs:
{json.dumps(cost_analysis.get('breakdown', [])[:5], indent=2)}
"""

        prompt = f"""Analyze the following Terraform configuration for a {cloud_provider.upper()} deployment:

{terraform_code}

{validation_summary}

{cost_summary}

Please provide:
1. **Code Quality Analysis**: Review the Terraform code for best practices, security, and optimization opportunities
2. **Cost Optimization Suggestions**: Provide specific, actionable recommendations to reduce the estimated monthly cost of ${cost_analysis.get('estimated_monthly_cost', 0):.2f}
3. **Security Review**: Identify any security concerns or improvements
4. **Performance Recommendations**: Suggest ways to improve performance and resource utilization
5. **Summary**: Provide a brief executive summary with priority recommendations

Format your response as JSON with these keys:
- code_quality_analysis: string
- cost_optimization_suggestions: list of strings
- security_review: string
- performance_recommendations: list of strings
- estimated_savings: string (estimated monthly/annual savings from recommendations)
- summary: string
"""
        return prompt

    def _call_claude(self, prompt: str) -> str:
        """Call Claude API"""
        message = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text

    def _call_gpt(self, prompt: str) -> str:
        """Call GPT API"""
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2048
        )
        return response.choices[0].message.content

    def _call_gemini(self, prompt: str) -> str:
        """Call Gemini API"""
        response = self.client.generate_content(prompt)
        return response.text

    def _parse_llm_response(
        self,
        response: str,
        cost_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Parse LLM response and extract recommendations"""
        try:
            # Try to parse as JSON first
            json_match = response.find('{')
            if json_match != -1:
                json_str = response[json_match:]
                json_str = json_str[:json_str.rfind('}') + 1]
                result = json.loads(json_str)
                return result
        except (json.JSONDecodeError, ValueError):
            pass

        # Fallback: structure the response
        return {
            "code_quality_analysis": self._extract_section(response, "Code Quality"),
            "cost_optimization_suggestions": self._extract_list(response, "Cost Optimization"),
            "security_review": self._extract_section(response, "Security"),
            "performance_recommendations": self._extract_list(response, "Performance"),
            "estimated_savings": "$0 - $0",
            "summary": self._extract_section(response, "Summary"),
            "raw_response": response
        }

    def _extract_section(self, text: str, section_name: str) -> str:
        """Extract a section from unstructured text"""
        lines = text.split('\n')
        section_text = []
        in_section = False

        for line in lines:
            if section_name.lower() in line.lower():
                in_section = True
                continue
            if in_section:
                if line.strip().startswith('**') or line.strip().startswith('#'):
                    break
                if line.strip():
                    section_text.append(line)

        return ' '.join(section_text).strip()

    def _extract_list(self, text: str, section_name: str) -> list:
        """Extract a list from unstructured text"""
        lines = text.split('\n')
        items = []
        in_section = False

        for line in lines:
            if section_name.lower() in line.lower():
                in_section = True
                continue
            if in_section:
                if line.strip().startswith('**') or line.strip().startswith('#'):
                    break
                if line.strip().startswith('-') or line.strip().startswith('•'):
                    items.append(line.strip()[1:].strip())

        return items
