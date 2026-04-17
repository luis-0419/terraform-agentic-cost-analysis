# Example Terraform files for Azure testing

terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
}

# Resource Group
resource "azurerm_resource_group" "main" {
  name     = "rg-terraform-demo"
  location = "East US"

  tags = {
    environment = "dev"
    project     = "terraform-cost-analysis"
  }
}

# Virtual Network
resource "azurerm_virtual_network" "main" {
  name                = "vnet-main"
  address_space       = ["10.0.0.0/16"]
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name
}

# Subnet
resource "azurerm_subnet" "main" {
  name                 = "subnet-main"
  resource_group_name  = azurerm_resource_group.main.name
  virtual_network_name = azurerm_virtual_network.main.name
  address_prefixes     = ["10.0.1.0/24"]
}

# Virtual Machine
resource "azurerm_virtual_machine" "main" {
  name                  = "vm-main"
  location              = azurerm_resource_group.main.location
  resource_group_name   = azurerm_resource_group.main.name
  vm_size               = "Standard_B2s"

  storage_image_reference {
    publisher = "Canonical"
    offer     = "UbuntuServer"
    sku       = "18.04-LTS"
    version   = "latest"
  }

  storage_os_disk {
    name              = "osdisk"
    caching           = "ReadWrite"
    create_option     = "FromImage"
    managed_disk_type = "Premium_LRS"
  }

  os_profile {
    computer_name  = "vm-main"
    admin_username = "azureuser"
  }

  tags = {
    Name = "production-vm"
    Env  = "prod"
  }
}

# App Service Plan
resource "azurerm_app_service_plan" "main" {
  name                = "asp-main"
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name
  kind                = "Linux"
  reserved            = true

  sku {
    tier = "Standard"
    size = "S1"
  }
}

# App Service
resource "azurerm_app_service" "main" {
  name                = "appservice-main-unique"
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name
  app_service_plan_id = azurerm_app_service_plan.main.id

  https_only = true

  tags = {
    Name = "web-app"
  }
}

# MySQL Database
resource "azurerm_mysql_server" "main" {
  name                             = "mysql-server-unique"
  location                         = azurerm_resource_group.main.location
  resource_group_name              = azurerm_resource_group.main.name
  administrator_login              = "sqladmin"
  administrator_login_password     = "P@ssw0rd1234!"  # ❌ Hardcoded password
  sku_name                         = "B_Gen5_1"
  storage_mb                       = 5120
  ssl_enforcement_enabled          = true
  public_network_access_enabled    = true
  backup_retention_days            = 7
  geo_redundant_backup_enabled     = false

  tags = {
    Name = "production-db"
  }
}
