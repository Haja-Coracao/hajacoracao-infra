"""Lista as funções Lambda existentes na conta/region atuais.

Credenciais vêm do AWS CLI (aws configure) ou variáveis de ambiente
(AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_SESSION_TOKEN).
Nunca coloque credenciais no código.
"""
import os

import boto3


def main() -> None:
    region = os.environ.get("AWS_REGION", "us-east-1")
    client = boto3.client("lambda", region_name=region)
    functions = client.list_functions()
    names = [f["FunctionName"] for f in functions.get("Functions", [])]
    print(f"Funcões existentes em {region}:")
    for name in names:
        print(f"  - {name}")


if __name__ == "__main__":
    main()