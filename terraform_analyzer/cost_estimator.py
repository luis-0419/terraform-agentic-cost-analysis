"""
Estimate cloud infrastructure costs from Terraform resources
"""

from typing import Dict, List, Any
import json


class CostEstimator:
    """Estimate monthly costs for cloud infrastructure"""

    # Approximate hourly costs (USD) - these should be updated regularly
    AWS_COSTS = {
        "aws_instance": {
            "t3.micro": 0.0104,
            "t3.small": 0.0208,
            "t3.medium": 0.0416,
            "m5.large": 0.096,
            "m5.xlarge": 0.192,
            "c5.large": 0.085,
            "c5.xlarge": 0.170,
        },
        "aws_db_instance": {
            "db.t3.micro": 0.017,
            "db.t3.small": 0.034,
            "db.m5.large": 0.193,
        },
        "aws_s3_bucket": 0.023,  # per GB per month
        "aws_ebs_volume": 0.1,  # per GB per month
        "aws_rds_aurora": 0.165,  # per instance hour
        "aws_lambda": 0.0000002,  # per 100ms (with 128MB)
        "aws_dynamodb_table": 0.25,  # per million write units
        "aws_elasticache_cluster": 0.034,  # cache.t3.micro per hour
    }

    AZURE_COSTS = {
        "azurerm_virtual_machine": {
            "Standard_B1s": 0.012,
            "Standard_B2s": 0.048,
            "Standard_D2s_v3": 0.096,
            "Standard_D4s_v3": 0.192,
        },
        "azurerm_mysql_server": 0.3365,  # General Purpose per hour
        "azurerm_postgresql_server": 0.3365,  # General Purpose per hour
        "azurerm_storage_account": 0.0184,  # per GB per month
        "azurerm_app_service": 0.65,  # B1 plan per day
        "azurerm_sql_server": 0.5,  # per hour (approximate)
    }

    GCP_COSTS = {
        "google_compute_instance": {
            "n1-standard-1": 0.0475,
            "n1-standard-2": 0.095,
            "n1-standard-4": 0.190,
            "e2-medium": 0.0252,
            "e2-standard-2": 0.067,
        },
        "google_sql_database_instance": 0.407,  # SQL per hour
        "google_storage_bucket": 0.020,  # per GB per month
        "google_cloud_run_service": 0.0000024,  # per CPU-second
    }

    OCI_COSTS = {
        "oci_core_instance": 0.0427,  # VM.Standard per hour
        "oci_database_db_system": 1.55,  # Database per hour
        "oci_objectstorage_bucket": 0.0255,  # per GB per month
    }

    def __init__(self):
        self.monthly_hours = 730  # Average hours per month

    def estimate_costs(
        self,
        parsed_resources: Dict[str, Any],
        cloud_provider: str
    ) -> Dict[str, Any]:
        """
        Estimate monthly costs for resources

        Args:
            parsed_resources: Parsed Terraform resources
            cloud_provider: Cloud provider (aws, azure, gcp, oci)

        Returns:
            Cost estimation results
        """
        resources = parsed_resources.get("resources", [])
        total_cost = 0.0
        cost_breakdown = []

        cost_map = {
            "aws": self.AWS_COSTS,
            "azure": self.AZURE_COSTS,
            "gcp": self.GCP_COSTS,
            "oci": self.OCI_COSTS
        }

        costs = cost_map.get(cloud_provider, {})

        for resource in resources:
            resource_type = resource.get("type")
            resource_name = resource.get("name")
            properties = resource.get("properties", {})

            estimated_cost = self._estimate_resource_cost(
                resource_type,
                properties,
                costs
            )

            if estimated_cost > 0:
                cost_breakdown.append({
                    "resource": f"{resource_type}.{resource_name}",
                    "estimated_monthly_cost": round(estimated_cost, 2)
                })
                total_cost += estimated_cost

        return {
            "total_resources": len(resources),
            "estimated_monthly_cost": round(total_cost, 2),
            "estimated_annual_cost": round(total_cost * 12, 2),
            "cost_per_day": round(total_cost / 30, 2),
            "breakdown": cost_breakdown,
            "confidence": self._calculate_confidence(resources)
        }

    def _estimate_resource_cost(
        self,
        resource_type: str,
        properties: Dict[str, str],
        costs: Dict
    ) -> float:
        """Estimate cost for a single resource"""
        if resource_type not in costs:
            return 0.0

        cost_info = costs[resource_type]

        # If it's a dictionary with instance types
        if isinstance(cost_info, dict):
            instance_type = properties.get("instance_type")
            if instance_type in cost_info:
                hourly_cost = cost_info[instance_type]
                return hourly_cost * self.monthly_hours
            else:
                # Default to cheapest option
                return min(cost_info.values()) * self.monthly_hours

        # If it's a simple cost per unit
        elif isinstance(cost_info, (int, float)):
            # For storage resources, estimate size
            if "storage" in resource_type.lower() or "s3" in resource_type.lower():
                estimated_size = int(properties.get("size", 100))  # GB
                return cost_info * estimated_size
            else:
                # For other resources, multiply by monthly hours
                return cost_info * self.monthly_hours

        return 0.0

    def _calculate_confidence(self, resources: List[Dict]) -> str:
        """Determine confidence level of cost estimate"""
        if len(resources) == 0:
            return "low"
        elif len(resources) <= 5:
            return "medium"
        else:
            return "high"
