# InfraAws/n8n_ec2.tf
# Sube o n8n (template brito-zip/n8n-example) numa EC2 com Docker.
# NOTA: NÃO cria buckets. haja-heart (e educational-n8n) já existem.

variable "n8n_instance_type" {
  description = "Tipo de instância EC2 para n8n"
  default     = "t3.medium"
}

variable "n8n_bucket_name" {
  description = "Bucket S3 existente (não criar aqui). Ex: haja-heart."
  default     = "haja-heart"
}

variable "n8n_domain" {
  description = "Domínio do n8n (opcional, se houver certificado emite HTTPS)"
  default     = "n8n"
}

data "aws_vpc" "default" {
  default = true
}

###############################################################################
# Security Group
###############################################################################

resource "aws_security_group" "sg_n8n" {
  name        = "sg_n8n_haja_coracao"
  description = "Acesso SSH, HTTP/HTTPS e n8n"
  vpc_id      = data.aws_vpc.default.id

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 5678
    to_port     = 5678
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "sg-n8n-haja-coracao"
  }
}

###############################################################################
# NOTA: IAM Role NÃO é criado aqui!
# Sua conta não tem permissão iam:CreateRole.
# Crie o role manualmente no AWS Console:
# - IAM → Roles → Create role → EC2 → Allow
# - Name: n8n-ec2-role
# - Attach policy: S3 access (ListBucket, GetObject, PutObject, DeleteObject)
###############################################################################
# NOTA: A INSTÂNCIA EC2 JÁ EXISTE no AWS (Era criada anteriormente).
# NÃO cria uma nova EC2. Usa a instância existente com IP: 34.198.14.95

data "aws_subnets" "main" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
}

data "aws_ami" "n8n" {
  most_recent = true
  owners      = ["self", "amazon"]

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

###############################################################################
# Importar workflow do n8n (depois que a EC2 estiver rodando)
###############################################################################

resource "null_resource" "importar_workflow_n8n" {
  # depends_on = [aws_instance.ec2_n8n] (EC2 existe manualmente)

  # Executa localmente: copia o JSON para a EC2 e importa via API
  provisioner "local-exec" {
      # Executa via bash (git-bash) para suportar scp/ssh no Windows
      command = <<-EOT
        bash -c '
          # 1) Copia o JSON para a EC2
          scp -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null \
              -i "${path.module}/chave-coracao.pem" \
              "${path.module}/n8n/workflows/Haja_Coracao_Relatorio_Diario_GYU.json" \
                            ubuntu@34.198.14.95:/tmp/Haja_Coracao_Relatorio_Diario_GYU.json

          # 2) Importa o workflow no n8n
          ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null \
              -i "${path.module}/chave-coracao.pem" \
              ubuntu@34.198.14.95 <<EOF
            for i in \$(seq 1 30); do
              if docker ps --format "{{.Names}}" | grep -q n8n-execute; then
                echo "n8n esta rodando"
                break
              fi
              sleep 2
            done

            curl -s -X POST http://localhost:5678/api/v1/workflows/import \\
              -H "Content-Type: application/json" \\
              -H "X-N8N-API-KEY: ***" \\
              --data-binary @/tmp/Haja_Coracao_Relatorio_Diario_GYU.json

            echo "Workflow importado com sucesso!"
          EOF
        '
      EOT
    }
}

###############################################################################

###############################################################################

###############################################################################
# Outputs
###############################################################################

output "url_n8n" {
  description = "URL de acesso ao n8n"
  value       = "http://34.198.14.95:5678"
}
