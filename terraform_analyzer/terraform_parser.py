"""
Terraform code parser using regex and HCL2 parsing
"""

import re
from typing import Dict, List, Any


class TerraformParser:
    """Parse Terraform HCL code to extract resources and configurations"""

    def __init__(self):
        pass

    def parse(self, terraform_code: str) -> Dict[str, Any]:
        """
        Parse Terraform code and extract resources

        Args:
            terraform_code: Raw Terraform HCL code

        Returns:
            Dictionary containing parsed resources
        """
        resources = self._extract_resources(terraform_code)
        variables = self._extract_variables(terraform_code)
        modules = self._extract_modules(terraform_code)
        providers = self._extract_providers(terraform_code)

        return {
            "resources": resources,
            "variables": variables,
            "modules": modules,
            "providers": providers,
            "resource_count": len(resources),
            "module_count": len(modules)
        }

    def _extract_resources(self, code: str) -> List[Dict[str, Any]]:
        """Extract resource blocks"""
        resources = []

        # Pattern: resource "type" "name" { ... }
        pattern = r'resource\s+"([^"]+)"\s+"([^"]+)"\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}'

        for match in re.finditer(pattern, code, re.DOTALL):
            resource_type = match.group(1)
            resource_name = match.group(2)
            resource_body = match.group(3)

            # Extract properties
            properties = self._extract_properties(resource_body)

            resources.append({
                "type": resource_type,
                "name": resource_name,
                "properties": properties,
                "full_id": f"{resource_type}.{resource_name}"
            })

        return resources

    def _extract_variables(self, code: str) -> List[Dict[str, Any]]:
        """Extract variable declarations"""
        variables = []

        # Pattern: variable "name" { ... }
        pattern = r'variable\s+"([^"]+)"\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}'

        for match in re.finditer(pattern, code, re.DOTALL):
            var_name = match.group(1)
            var_body = match.group(2)

            # Extract type and default
            var_type = self._extract_value(var_body, "type")
            var_default = self._extract_value(var_body, "default")

            variables.append({
                "name": var_name,
                "type": var_type,
                "default": var_default
            })

        return variables

    def _extract_modules(self, code: str) -> List[Dict[str, Any]]:
        """Extract module declarations"""
        modules = []

        # Pattern: module "name" { ... }
        pattern = r'module\s+"([^"]+)"\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}'

        for match in re.finditer(pattern, code, re.DOTALL):
            module_name = match.group(1)
            module_body = match.group(2)

            # Extract source
            source = self._extract_value(module_body, "source")

            modules.append({
                "name": module_name,
                "source": source
            })

        return modules

    def _extract_providers(self, code: str) -> List[Dict[str, Any]]:
        """Extract provider configurations"""
        providers = []

        # Pattern: provider "name" { ... } or terraform { required_providers { ... } }
        pattern = r'provider\s+"([^"]+)"\s*\{([^}]*)\}'

        for match in re.finditer(pattern, code, re.DOTALL):
            provider_name = match.group(1)
            provider_body = match.group(2)

            providers.append({
                "name": provider_name,
                "config": provider_body.strip()
            })

        return providers

    def _extract_properties(self, block_content: str) -> Dict[str, str]:
        """Extract key-value properties from a block"""
        properties = {}

        # Simple pattern: key = value
        pattern = r'(\w+)\s*=\s*(["\']?)([^,\n}]+)\2'

        for match in re.finditer(pattern, block_content):
            key = match.group(1)
            value = match.group(3).strip()
            properties[key] = value

        return properties

    def _extract_value(self, block_content: str, key: str) -> str:
        """Extract a specific value from a block"""
        pattern = rf'{key}\s*=\s*(["\']?)([^,\n}}]+)\1'
        match = re.search(pattern, block_content)

        if match:
            return match.group(2).strip()

        return None
