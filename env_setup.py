"""Load credentials from .env, export environment vars, and run Terraform deploy."""
import os
from pathlib import Path

from dotenv import load_dotenv


def main():
    env_path = Path(__file__).with_name('.env')
    if not env_path.exists():
        raise FileNotFoundError('.env file not found. Copy .env.example to .env and fill values.')

    load_dotenv(dotenv_path=env_path)

    required = [
        'AZURE_CLIENT_ID',
        'AZURE_TENANT_ID',
        'AZURE_CLIENT_SECRET',
        'AZURE_OPENAI_ENDPOINT',
        'AZURE_SUBSCRIPTION_ID',
        'AZURE_LOCATION',
    ]

    for key in required:
        if not os.getenv(key):
            raise ValueError(f"Required env var {key} is missing in .env")

    os.environ['ARM_SUBSCRIPTION_ID'] = os.getenv('AZURE_SUBSCRIPTION_ID')
    os.environ['ARM_TENANT_ID'] = os.getenv('AZURE_TENANT_ID')
    os.environ['ARM_CLIENT_ID'] = os.getenv('AZURE_CLIENT_ID')
    os.environ['ARM_CLIENT_SECRET'] = os.getenv('AZURE_CLIENT_SECRET')

    # Configure the region in main.tf from env variable reference
    print('\nLoaded credentials from .env')
    print('AZURE_LOCATION:', os.getenv('AZURE_LOCATION'))
    print('AZURE_OPENAI_ENDPOINT:', os.getenv('AZURE_OPENAI_ENDPOINT'))

    # Terraform commands
    print('\nRunning Terraform init/plan/apply...')
    os.system('terraform init')
    os.system('terraform plan -out=tfplan')
    os.system('terraform apply -auto-approve tfplan')

    print('\nDone. Now run python hello.py with same environment loaded.')


if __name__ == '__main__':
    main()
