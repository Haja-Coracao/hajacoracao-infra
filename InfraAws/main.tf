# Não esqueça do "terraform init"
# Não esqueçam de configurar as credenciais (aws configure e aws configure set aws_session_token)
# A Chave .pem para acesso é o labuser do console da AWS (AWS Details > Download PEM)

# Para iniciar: terraform apply -auto-approve
# Para apagar: terraform destroy -auto-approve

# Aguarde aproximadamente 7 minutos para tentar acessar a URL

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.92"
    }
    tls = {
      source  = "hashicorp/tls"
      version = "~> 4.0"
    }
    local = {
      source  = "hashicorp/local"
      version = "~> 2.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }

  required_version = ">= 1.2"
}

provider "aws" {
  region = var.aws_region
}

# Gerar chave SSH automaticamente
resource "random_id" "key_id" {
  byte_length = 4
}

resource "tls_private_key" "ssh_key" {
  algorithm = "RSA"
  rsa_bits  = 2048
}

resource "aws_key_pair" "generated_key" {
  key_name   = "vockey-${random_id.key_id.hex}"
  public_key = tls_private_key.ssh_key.public_key_openssh
}

# Salvar a chave privada localmente
resource "local_file" "private_key" {
  content  = tls_private_key.ssh_key.private_key_pem
  filename = "./${aws_key_pair.generated_key.key_name}.pem"
  file_permission = "0600"
}

########################################################
# Infraestrutura base da AWS
# - 1 EC2
# - Data Integration na EC2 (pendente) 
# - 3 Buckets S3 para Data Lake
########################################################

# SECURITY GROUP E EC2 DATA INTEGRATION - EXISTENTE (não criar)
# Data Integration - EC2 existente, não gerenciado por Terraform

# Kali - EC2 existente, não gerenciado por Terraform

# Grafana - EC2 existente, não gerenciado por Terraform

########################################################
# API Gateway e Lambda (não existe)
########################################################

data "aws_iam_role" "lab_role_from_profile" {
  name = "LabRole"
}

# Função Lambda - Raw para Trusted
data "archive_file" "lambda_raw_zip" {
  type        = "zip"
  source_file = "./lambda_raw.py"
  output_path = "lambda_raw.zip"
}

# Função Lambda
resource "aws_lambda_function" "lambda_function_raw" {
  function_name = "lambda-raw-to-trusted-haja-coracao"
  handler       = "lambda_raw.handler"
  runtime       = "python3.12"
  role          = data.aws_iam_role.lab_role_from_profile.arn
  filename      = data.archive_file.lambda_raw_zip.output_path
  source_code_hash = data.archive_file.lambda_raw_zip.output_base64sha256
  tags = {
    Name = "lambda-raw-to-trusted-haja-coracao"
  }
}

# Permissão para o S3 invocar a Lambda
resource "aws_lambda_permission" "allow_s3_invoke_raw" {
  statement_id  = "AllowExecutionFromS3Raw-${random_id.key_id.hex}"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.lambda_function_raw.function_name
  principal     = "s3.amazonaws.com"
  source_arn    = "arn:aws:s3:::${var.bucket_raw_name}"
}

# NOTIFICAÇÃO DO BUCKET (gatilho)


# Configuração da Função Lambda - Trusted para Client
########################################################

# Arquivo com código para função lambda
data "archive_file" "lambda_trusted_zip" {
  type        = "zip"
  source_file = "./lambda_trusted.py"
  output_path = "lambda_trusted.zip"
}

# Função Lambda
resource "aws_lambda_function" "lambda_function_trusted" {
  function_name = "lambda-trusted-to-client-haja-coracao"
  handler       = "lambda_trusted.handler"
  runtime       = "python3.12"
  role          = data.aws_iam_role.lab_role_from_profile.arn
  filename      = data.archive_file.lambda_trusted_zip.output_path
  source_code_hash = data.archive_file.lambda_trusted_zip.output_base64sha256
  tags = {
    Name = "lambda-trusted-to-client-haja-coracao"
  }
}

# Permissão para o S3 invocar a Lambda
resource "aws_lambda_permission" "allow_s3_invoke_trusted" {
  statement_id  = "AllowExecutionFromS3Trusted-${random_id.key_id.hex}"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.lambda_function_trusted.function_name
  principal     = "s3.amazonaws.com"
  source_arn    = "arn:aws:s3:::${var.bucket_trusted_name}"
}


variable "pyspark_generator" {
  type        = string
  description = "Nome do script responsável pela geração dos dados"
  default     = "gerador_batimentos.py"
}

# variable "pyspark_processor" {
#   type        = string
#   description = "Nome do script responsável pelo tratamento dos dados"
#   default     = "tratamento_batimentos.py"
# }
# DATA LAKE


########################################################


########################################################
# Configuração do ambiente de teste de segurança (Kali)
########################################################

# Data source para obter região atual
data "aws_region" "current" {}

# Scripts da pipeline Kali compactados
data "archive_file" "kali_scripts" {
  type        = "zip"
  source_dir  = "./Scripts_Pipeline_Kali"
  output_path = "./Scripts_Pipeline_Kali.zip"
}

# ========================================
# RELATÓRIOS (Pasta relatorios/ no projeto)
# ========================================

# Arquivos de diário e métricas (relatorios/diarios/)
resource "null_resource" "relatorios_diarios" {
  triggers = {
    relatorio_diario = "relatorios/diarios/relatorio_diario_2026-10-25.html"
    metricas_diario = "relatorios/diarios/metricas_diario_2026-10-25.json"
  }
}

# Arquivos de consolidados de jogos (relatorios/consolidados/)
resource "null_resource" "relatorios_consolidados" {
  triggers = {
    jogos_fim_de_semana_html = "relatorios/consolidados/jogos_fim_de_semana_2026-10-24_2026-10-25.html"
    jogos_fim_de_semana_json = "relatorios/consolidados/jogos_fim_de_semana_2026-10-24_2026-10-25.json"
  }
}

# Obs: Para os snapshots de jogos, use o script backfill_bucket.sh
# ou o comando aws s3 sync para sincronizar manualmente.
