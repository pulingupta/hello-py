"""Fetch Azure credentials via Azure CLI (az login) and write to .env."""
import json
import os
import subprocess
from pathlib import Path


def get_azure_subscriptions():
    # Ensure user is logged in
    subprocess.check_call(['az', 'account', 'show'], stdout=subprocess.DEVNULL)
    output = subprocess.check_output(['az', 'account', 'list', '--output', 'json'], text=True)
    subs = json.loads(output)
    return subs


def get_current_account():
    output = subprocess.check_output(['az', 'account', 'show', '--output', 'json'], text=True)
    return json.loads(output)


def update_env_file(env_path: Path, data: dict):
    lines = []
    if env_path.exists():
        lines = env_path.read_text().splitlines()

    keys = list(data.keys())
    existing = {line.split('=')[0].strip(): i for i, line in enumerate(lines) if '=' in line}

    for key, value in data.items():
        new_line = f'{key}="{value}"'
        if key in existing:
            lines[existing[key]] = new_line
        else:
            lines.append(new_line)

    env_path.write_text('\n'.join(lines) + '\n')


def main():
    env_path = Path('.env')
    if not env_path.exists():
        print('No .env found, creating from example...')
        example = Path('.env.example')
        if example.exists():
            env_path.write_text(example.read_text())

    subs = get_azure_subscriptions()
    if not subs:
        raise SystemExit('No Azure subscriptions found. Ensure you have permission.')

    current = get_current_account()
    subscription = current.get('id')
    tenant = current.get('tenantId')

    access_token_data = subprocess.check_output([
        'az', 'account', 'get-access-token', '--resource', 'https://management.azure.com/', '--output', 'json'
    ], text=True)
    access_token = json.loads(access_token_data).get('accessToken', '')

    # Note: client_id/client_secret not returned by az account get-access-token;
    # this script can only update subscription+tenant endpoint for use with az cli auth flows.
    # For service principal creds, set them manually or use az ad sp create-for-rbac.

    set_values = {
        'AZURE_SUBSCRIPTION_ID': subscription,
        'AZURE_TENANT_ID': tenant,
        'AZURE_OPENAI_ENDPOINT': os.environ.get('AZURE_OPENAI_ENDPOINT', '<your-cognitive-url>'),
    }

    update_env_file(env_path, set_values)

    print('Updated .env with subscription, tenant and endpoint placeholders.')
    print('Please set AZURE_CLIENT_ID and AZURE_CLIENT_SECRET from your service principal if not already set.')


if __name__ == '__main__':
    main()
