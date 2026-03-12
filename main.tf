terraform {
  required_version = ">= 1.6.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.80"
    }
  }
}

provider "azurerm" {
  features {}
}

# Resource group
resource "azurerm_resource_group" "rg" {
  name     = "rg-foundry-agent"
  location = "swedencentral"
}

# User-assigned managed identity
resource "azurerm_user_assigned_identity" "agent_identity" {
  name                = "agent-foundry-identity"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
}

# Storage account as an example dependency (for logs / data state)
resource "azurerm_storage_account" "storage" {
  name                     = "foundryagent${random_string.suffix.result}"
  resource_group_name      = azurerm_resource_group.rg.name
  location                 = azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
}

resource "random_string" "suffix" {
  length  = 8
  upper   = false
  special = false
}

# NOTE: Azure OpenAI service is generally deployed through Azure portal / CLI; create with azurerm resource if supported.
# Example stub for Azure OpenAI Account resource.
resource "azurerm_cognitive_account" "openai" {
  name                = "cog-openai-agent"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  kind                = "OpenAI"
  sku_name            = "S0"

  identity {
    type = "SystemAssigned"
  }

  properties = {
    publicNetworkAccess = "Enabled"
  }
}

output "resource_group_name" {
  value = azurerm_resource_group.rg.name
}

output "identity_client_id" {
  value = azurerm_user_assigned_identity.agent_identity.client_id
}

output "cognitive_endpoint" {
  value = azurerm_cognitive_account.openai.endpoint
}
