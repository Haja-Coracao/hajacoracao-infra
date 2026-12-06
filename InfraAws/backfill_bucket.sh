#!/usr/bin/env bash
# =============================================================================
# SCRIPT: backfill_bucket.sh
# Sincroniza a pasta local (relatorios/) para um bucket S3 existente.
# Uso:
#   export AWS_PROFILE=seu-perfil   # ou aws configure / variáveis de ambiente
#   BUCKET=haja-coracao-raw bash backfill_bucket.sh
# =============================================================================
set -euo pipefail

BUCKET="${BUCKET:-haja-coracao-raw}"
LOCAL_DIR="${LOCAL_DIR:-$(cd "$(dirname "$0")" && pwd)/relatorios}"

aws sts get-caller-identity >/dev/null

echo "=== Sincronizando $LOCAL_DIR -> s3://$BUCKET/ ==="
aws s3 sync "$LOCAL_DIR" "s3://$BUCKET/"

echo "=== Sincronização concluída ==="