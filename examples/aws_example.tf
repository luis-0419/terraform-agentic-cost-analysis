# Example Terraform files for testing the analyzer

provider "aws" {
  region = "us-east-1"
}

# Example: EC2 Instance
resource "aws_instance" "web_server" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.micro"

  tags = {
    Name        = "web-server"
    Environment = "dev"
    Owner       = "terraform"
  }
}

# Example: RDS Database
resource "aws_db_instance" "main" {
  allocated_storage    = 100
  db_name              = "mydb"
  engine               = "mysql"
  engine_version       = "5.7"
  instance_class       = "db.t3.micro"
  username             = "admin"
  password             = "change-me"  # ❌ Security issue: hardcoded password
  parameter_group_name = "default.mysql5.7"
  skip_final_snapshot  = true

  tags = {
    Name = "prod-database"
  }
}

# Example: S3 Bucket
resource "aws_s3_bucket" "data_bucket" {
  bucket = "my-data-bucket-unique-name"

  tags = {
    Name = "data-storage"
  }
}

# Example: Security Group
resource "aws_security_group" "web" {
  name_prefix = "web-"

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]  # ⚠️ Warning: Open to world
  }

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]  # ⚠️ Warning: Open to world
  }

  tags = {
    Name = "web-sg"
  }
}
