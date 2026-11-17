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
# IAM Role + Policy (acesso S3 ao bucket existente)
###############################################################################

data "aws_iam_policy_document" "n8n_assume_role" {
  statement {
    effect = "Allow"
    principals {
      type        = "Service"
      identifiers = ["ec2.amazonaws.com"]
    }
    actions = ["sts:AssumeRole"]
  }
}

resource "aws_iam_role" "n8n_ec2_role" {
  name = "n8n-ec2-role"
  assume_role_policy = data.aws_iam_policy_document.n8n_assume_role.json
}

resource "aws_iam_role_policy" "n8n_s3_access" {
  name = "n8n-s3-access"
  role = aws_iam_role.n8n_ec2_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:ListBucket",
          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject"
        ]
        Resource = [
          "arn:aws:s3:::${var.n8n_bucket_name}",
          "arn:aws:s3:::${var.n8n_bucket_name}/*"
        ]
      }
    ]
  })
}

###############################################################################
# EC2 com Docker + n8n
###############################################################################

resource "aws_instance" "ec2_n8n" {
  ami                    = "ami-08c40ec9ead489470"
  instance_type          = var.n8n_instance_type
  key_name               = aws_key_pair.generated_key.key_name
  vpc_security_group_ids = [aws_security_group.sg_n8n.id]
  iam_instance_profile   = aws_iam_role.n8n_ec2_role.name
  associate_public_ip_address = true
  subnet_id = element(data.aws_subnets.main.ids, 0)

  root_block_device {
    volume_size = 30
    volume_type = "gp2"
    delete_on_termination = true
  }

  user_data = file("${path.module}/n8n-userdata.sh")

  tags = {
    Name = "ec2-n8n-haja-coracao"
  }
}

data "aws_subnets" "main" {
  filter {
    name   = "tag:Name"
    values = ["*"]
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
# Outputs
###############################################################################

output "url_n8n" {
  description = "URL de acesso ao n8n"
  value       = "http://${aws_instance.ec2_n8n.public_ip}:5678"
}
