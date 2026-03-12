# hello-py

## Overview

This repo contains a minimal Python sample (`hello.py`) and Terraform infra config (`main.tf`) for Azure OpenAI/Foundry-style agent provisioning.

## Azure region

- Configured region: `swedencentral`

## Prerequisites

1. Install Terraform 1.6+ and Azure CLI.
2. Install Python packages:

```bash
pip install azure-identity azure-ai-openai
```

3. Azure login and subscription:

```bash
az login
az account set --subscription "<your-subscription-id>"
```

4. Set required env vars for Python sample:

```bash
export AZURE_CLIENT_ID="..."
export AZURE_TENANT_ID="..."
export AZURE_CLIENT_SECRET="..."
export AZURE_OPENAI_ENDPOINT="https://<your-cognitive-name>.cognitiveservices.azure.com/"
```

## Environment variable setup

1. Copy `.env.example` to `.env` and fill values:

```bash
cp .env.example .env
# edit .env with your Azure credentials
```

2. Install Python modules:

```bash
pip install python-dotenv
```

3. Run env setup to deploy Azure resources:

```bash
python env_setup.py
```

This script reads `.env`, exports Azure AD service principal values as ARM_* vars, and runs Terraform.

## Terraform tasks

Tasks are in `.vscode/tasks.json`:

- `Terraform Init`  - initialize Terraform providers
- `Terraform Plan`  - plan infra changes
- `Terraform Apply` - apply infra in `swedencentral`

### CLI flow

```bash
terraform init
terraform plan -out=tfplan
terraform apply -auto-approve tfplan
```

## Run Python agent sample

The sample currently does:
- `print("helloworld")`
- connect to Azure OpenAI client with `DefaultAzureCredential`
- create/update a deployment with `deployments.create_or_update()` as a Foundry-style placeholder

Use VS Code task: `Run Hello.py` or:

```bash
python hello.py
```
