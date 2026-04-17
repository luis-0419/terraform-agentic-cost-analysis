# Example Terraform files for GCP testing

terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_region
}

variable "gcp_project_id" {
  description = "GCP Project ID"
  type        = string
}

variable "gcp_region" {
  description = "GCP Region"
  type        = string
  default     = "us-central1"
}

# Compute Instance
resource "google_compute_instance" "web" {
  name         = "web-server"
  machine_type = "e2-medium"
  zone         = "${var.gcp_region}-a"

  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-11"
      size  = 20
    }
  }

  network_interface {
    network = "default"

    access_config {
      // Include this section to give the VM an external IP address
    }
  }

  metadata = {
    ssh-keys = "debian:ssh-rsa AAAAB3NzaC1yc2E... example@example.com"
  }

  tags = ["web", "production"]

  labels = {
    environment = "production"
    team        = "devops"
  }
}

# Cloud Storage Bucket
resource "google_storage_bucket" "data" {
  name          = "gs-data-bucket-${var.gcp_project_id}"
  location      = var.gcp_region
  force_destroy = false

  uniform_bucket_level_access = true

  versioning {
    enabled = true
  }

  labels = {
    environment = "production"
    purpose     = "data-storage"
  }
}

# Cloud SQL Instance
resource "google_sql_database_instance" "main" {
  name             = "mysql-instance"
  database_version = "MYSQL_8_0"
  region           = var.gcp_region

  settings {
    tier          = "db-f1-micro"
    backup_configuration {
      enabled                        = true
      start_time                     = "03:00"
      location                       = var.gcp_region
      backup_retention_settings {
        retained_backups = 30
        retention_unit   = "COUNT"
      }
    }

    database_flags {
      name  = "cloudsql_iam_authentication"
      value = "on"
    }

    ip_configuration {
      authorized_networks {
        value           = "0.0.0.0/0"  # ⚠️ Warning: Open to world
        name            = "office"
      }
      require_ssl = true
    }
  }
}

# Cloud Run Service
resource "google_cloud_run_service" "api" {
  name     = "api-service"
  location = var.gcp_region

  template {
    spec {
      containers {
        image = "gcr.io/${var.gcp_project_id}/api:latest"

        env {
          name  = "PORT"
          value = "8080"
        }
      }
    }
  }

  labels = {
    environment = "production"
  }
}

# Cloud Run Service IAM
resource "google_cloud_run_service_iam_member" "public" {
  service = google_cloud_run_service.api.name
  role    = "roles/run.invoker"
  member  = "allUsers"  # ⚠️ Warning: Public access
}
