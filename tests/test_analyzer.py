"""
Basic tests for Terraform Analyzer
"""

import pytest
from terraform_analyzer.terraform_parser import TerraformParser
from terraform_analyzer.validators import TerraformValidator
from terraform_analyzer.cost_estimator import CostEstimator


class TestTerraformParser:
    """Test Terraform parser functionality"""

    def setup_method(self):
        self.parser = TerraformParser()

    def test_parse_resources(self):
        """Test resource extraction"""
        tf_code = '''
        resource "aws_instance" "web" {
            ami           = "ami-123456"
            instance_type = "t3.micro"
        }
        '''

        result = self.parser.parse(tf_code)
        assert len(result["resources"]) == 1
        assert result["resources"][0]["type"] == "aws_instance"
        assert result["resources"][0]["name"] == "web"

    def test_parse_variables(self):
        """Test variable extraction"""
        tf_code = '''
        variable "instance_type" {
            type    = string
            default = "t3.micro"
        }
        '''

        result = self.parser.parse(tf_code)
        assert len(result["variables"]) == 1

    def test_parse_modules(self):
        """Test module extraction"""
        tf_code = '''
        module "vpc" {
            source = "./modules/vpc"
        }
        '''

        result = self.parser.parse(tf_code)
        assert len(result["modules"]) == 1


class TestTerraformValidator:
    """Test validation functionality"""

    def setup_method(self):
        self.validator = TerraformValidator()

    def test_security_check_hardcoded_secret(self):
        """Test hardcoded secret detection"""
        tf_code = '''
        resource "aws_db_instance" "main" {
            password = "MySuperSecret123"
        }
        '''

        result = self.validator.validate(tf_code, "aws")
        assert not result["valid"]
        assert any("secret" in str(e).lower() for e in result["errors"])

    def test_security_check_public_access(self):
        """Test public access detection"""
        tf_code = '''
        resource "aws_security_group" "main" {
            ingress {
                cidr_blocks = ["0.0.0.0/0"]
            }
        }
        '''

        result = self.validator.validate(tf_code, "aws")
        assert len(result["warnings"]) > 0

    def test_best_practices_hardcoded_ips(self):
        """Test hardcoded IP detection"""
        tf_code = '''
        resource "aws_security_group_rule" "main" {
            cidr_blocks = ["192.168.1.1"]
        }
        '''

        result = self.validator.validate(tf_code, "aws")
        assert any("ip" in str(w).lower() for w in result["warnings"])


class TestCostEstimator:
    """Test cost estimation"""

    def setup_method(self):
        self.estimator = CostEstimator()

    def test_estimate_aws_instance(self):
        """Test EC2 instance cost estimation"""
        resources = {
            "resources": [
                {
                    "type": "aws_instance",
                    "name": "web",
                    "properties": {"instance_type": "t3.micro"}
                }
            ]
        }

        result = self.estimator.estimate_costs(resources, "aws")
        assert result["estimated_monthly_cost"] > 0
        assert result["estimated_monthly_cost"] < 1000  # Reasonable upper bound

    def test_estimate_multiple_resources(self):
        """Test multiple resource cost estimation"""
        resources = {
            "resources": [
                {
                    "type": "aws_instance",
                    "name": "web",
                    "properties": {"instance_type": "t3.micro"}
                },
                {
                    "type": "aws_s3_bucket",
                    "name": "data",
                    "properties": {"size": "100"}
                }
            ]
        }

        result = self.estimator.estimate_costs(resources, "aws")
        assert len(result["breakdown"]) == 2
        assert result["total_resources"] == 2

    def test_cost_confidence(self):
        """Test confidence calculation"""
        # No resources
        resources = {"resources": []}
        result = self.estimator.estimate_costs(resources, "aws")
        assert result["confidence"] == "low"

        # Few resources
        resources = {"resources": [{"type": "aws_instance", "name": "web", "properties": {}}]}
        result = self.estimator.estimate_costs(resources, "aws")
        assert result["confidence"] == "medium"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
