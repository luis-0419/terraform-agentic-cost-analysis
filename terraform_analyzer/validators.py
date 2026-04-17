"""
Terraform code validators for security, best practices, and syntax
"""

import re
from typing import Dict, List, Any


class TerraformValidator:
    """Validate Terraform code for best practices and common issues"""

    # Security rules
    SECURITY_RULES = {
        "no_public_access": {
            "patterns": ["publicly_accessible.*=.*true", "public_ip"],
            "severity": "error",
            "message": "Resource may be publicly accessible"
        },
        "encryption_enabled": {
            "patterns": ["encryption.*=.*false", "encrypted.*=.*false"],
            "severity": "warning",
            "message": "Encryption should be enabled"
        },
        "hardcoded_secrets": {
            "patterns": [r'password\s*=\s*"[^"]+', r'api_key\s*=\s*"[^"]+'],
            "severity": "error",
            "message": "Hardcoded secrets detected"
        },
        "missing_tags": {
            "patterns": [],
            "severity": "warning",
            "message": "Resources should have tags for organization"
        }
    }

    # Best practices rules
    BEST_PRACTICES = {
        "use_variables": {
            "description": "Use variables instead of hardcoded values",
            "severity": "warning"
        },
        "use_locals": {
            "description": "Consider using locals for repeated values",
            "severity": "info"
        },
        "module_organization": {
            "description": "Organize code into reusable modules",
            "severity": "info"
        }
    }

    def validate(self, terraform_code: str, cloud_provider: str = "unknown") -> Dict[str, Any]:
        """
        Validate Terraform code

        Args:
            terraform_code: Raw Terraform HCL code
            cloud_provider: Cloud provider for specific validations

        Returns:
            Validation results dictionary
        """
        errors = []
        warnings = []
        info_messages = []

        # Run security checks
        errors.extend(self._check_security(terraform_code))

        # Run best practices checks
        warnings.extend(self._check_best_practices(terraform_code))

        # Cloud-specific validations
        if cloud_provider == "aws":
            errors.extend(self._validate_aws(terraform_code))
        elif cloud_provider == "azure":
            errors.extend(self._validate_azure(terraform_code))
        elif cloud_provider == "gcp":
            errors.extend(self._validate_gcp(terraform_code))
        elif cloud_provider == "oci":
            errors.extend(self._validate_oci(terraform_code))

        # Check for syntax issues
        info_messages.extend(self._check_syntax(terraform_code))

        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings,
            "info": info_messages,
            "total_issues": len(errors) + len(warnings)
        }

    def _check_security(self, code: str) -> List[Dict[str, str]]:
        """Check for security issues"""
        issues = []

        # Check for hardcoded secrets
        secret_patterns = [r'password\s*=\s*"[^"]*"', r'api_key\s*=\s*"[^"]*"']
        for pattern in secret_patterns:
            if re.search(pattern, code, re.IGNORECASE):
                issues.append({
                    "type": "security",
                    "severity": "error",
                    "message": "Hardcoded secrets detected - use variables or secrets management"
                })

        # Check for public access
        if re.search(r'publicly_accessible\s*=\s*true', code, re.IGNORECASE):
            issues.append({
                "type": "security",
                "severity": "error",
                "message": "Public accessibility enabled - ensure this is intentional"
            })

        # Check for unencrypted resources
        if re.search(r'encrypted\s*=\s*false', code, re.IGNORECASE):
            issues.append({
                "type": "security",
                "severity": "warning",
                "message": "Unencrypted storage detected - enable encryption"
            })

        return issues

    def _check_best_practices(self, code: str) -> List[Dict[str, str]]:
        """Check for best practices violations"""
        issues = []

        # Check if using hardcoded values
        hardcoded_ips = re.findall(r'"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"', code)
        if hardcoded_ips:
            issues.append({
                "type": "best_practice",
                "severity": "warning",
                "message": f"Found {len(hardcoded_ips)} hardcoded IP addresses - use variables"
            })

        # Check for missing tags (AWS/Azure)
        resource_count = len(re.findall(r'resource\s+"', code))
        tags_count = len(re.findall(r'tags\s*=', code))

        if resource_count > 0 and tags_count == 0:
            issues.append({
                "type": "best_practice",
                "severity": "warning",
                "message": "Consider adding tags to resources for organization and cost tracking"
            })

        # Check for local values usage
        if "locals" not in code and resource_count > 5:
            issues.append({
                "type": "best_practice",
                "severity": "info",
                "message": "Consider using locals to reduce code duplication"
            })

        return issues

    def _check_syntax(self, code: str) -> List[Dict[str, str]]:
        """Check for basic syntax issues"""
        issues = []

        # Check for unmatched braces
        open_braces = code.count("{")
        close_braces = code.count("}")

        if open_braces != close_braces:
            issues.append({
                "type": "syntax",
                "severity": "error",
                "message": f"Unmatched braces: {open_braces} open, {close_braces} close"
            })

        return issues

    def _validate_aws(self, code: str) -> List[Dict[str, str]]:
        """AWS-specific validations"""
        issues = []

        # Check for default VPC usage
        if "default_vpc" in code.lower():
            issues.append({
                "type": "aws",
                "severity": "warning",
                "message": "Using default VPC - consider creating custom VPC"
            })

        # Check for IAM policy issues
        if "Action.*:*" in code or '"*"' in code and "action" in code.lower():
            issues.append({
                "type": "aws",
                "severity": "error",
                "message": "Overly permissive IAM policies detected"
            })

        return issues

    def _validate_azure(self, code: str) -> List[Dict[str, str]]:
        """Azure-specific validations"""
        issues = []

        # Check for HTTPS enforcement
        if "https_only" in code and "https_only.*=.*false" in code:
            issues.append({
                "type": "azure",
                "severity": "warning",
                "message": "HTTPS should be enforced on web apps"
            })

        return issues

    def _validate_gcp(self, code: str) -> List[Dict[str, str]]:
        """GCP-specific validations"""
        issues = []

        # Check for Cloud SQL encryption
        if "google_sql_database_instance" in code and "database_version" in code:
            if "encrypted" not in code.lower():
                issues.append({
                    "type": "gcp",
                    "severity": "warning",
                    "message": "Cloud SQL should use encryption"
                })

        return issues

    def _validate_oci(self, code: str) -> List[Dict[str, str]]:
        """OCI-specific validations"""
        issues = []

        return issues
