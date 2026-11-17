#!/bin/bash
# user_data para subir el n8n no EC2 HajaCoracao (template: brito-zip/n8n-example)
set -eux

export DEBIAN_FRONTEND=noninteractive

# 1) Dependencias del sistema
apt-get update -y
apt-get install -y ca-certificates curl gnupg git

# 2) Docker (repositorio oficial)
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg
chmod a+r /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$UBUNTU_CODENAME") stable" > /etc/apt/sources.list.d/docker.list
apt-get update -y
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 3) Permitir que el usuario ubuntu ejecute docker (sen sudo)
usermod -aG docker ubuntu

# 4) Clonar el template n8n
cd /opt
git clone https://github.com/brito-zip/n8n-example.git
cd n8n-example/provisioning

# 5) .env (ajusta dominio/email conforme el tuo entorno)
cat > .env <<'EOF'
DOMAIN_NAME=haja-coracao.school
SUBDOMAIN=n8n
SSL_EMAIL=gustavo.spresilli@sptech.school
GENERIC_TIMEZONE=America/Sao_Paulo
N8N_RUNNERS_AUTH_TOKEN=***
EOF

# 6) Subir n8n en Docker
docker compose up -d

# 7) Aguardar el n8n estar listo
for i in $(seq 1 30); do
  if docker compose ps | grep -q "Up"; then
    echo "n8n está rodando"
    break
  fi
  sleep 2
done

echo "n8n: http://<IP_PUBLICA_DA_EC2>:5678"
