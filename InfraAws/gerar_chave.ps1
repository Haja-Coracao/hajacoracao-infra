<#
.SYNOPSIS
  Gera uma chave SSH nova e a importa no AWS EC2 Key Pair.
.DESCRIPTION
  NÃO guarde credenciais neste arquivo. Use o perfil padrão do AWS CLI
  (aws configure) ou as variáveis de ambiente AWS_ACCESS_KEY_ID etc.
.EXAMPLE
  .\gerar_chave.ps1 -KeyName haja-coracao-key -Ec2Host 34.198.14.95 -Ec2User ubuntu
#>
param(
    [string]$KeyName = "haja-coracao-key",
    [string]$PemPath = ".\haja-coracao-key.pem",
    [string]$Ec2Host = "34.198.14.95",
    [string]$Ec2User = "ubuntu"
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command aws -ErrorAction SilentlyContinue)) {
    Write-Host "[ERRO] AWS CLI não encontrado no PATH." -ForegroundColor Red
    exit 1
}

Write-Host "=== Gerando chave SSH ===" -ForegroundColor Yellow
ssh-keygen -t rsa -b 2048 -f $PemPath -N "" -q
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERRO] Falha ao gerar a chave." -ForegroundColor Red
    exit 1
}
Write-Host "[OK] Chave privada: $PemPath" -ForegroundColor Green
Write-Host "[OK] Chave pública: $PemPath.pub" -ForegroundColor Green

Write-Host "=== Importando chave no EC2 Key Pair ($KeyName) ===" -ForegroundColor Yellow
aws ec2 import-key-pair --key-name $KeyName --public-key-material "file://$PemPath.pub"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERRO] Falha ao importar a chave no AWS." -ForegroundColor Red
    exit 1
}

Write-Host "=== Testando SSH em ${Ec2User}@${Ec2Host} ===" -ForegroundColor Yellow
ssh -i $PemPath "${Ec2User}@${Ec2Host}" "hostname"