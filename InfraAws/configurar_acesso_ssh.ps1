<#
============================================================
SCRIPT: Configuração de Acesso SSH - EC2 Haja Coração
============================================================
Objetivo: Baixar a chave SSH, configurar permissões e testar conexão
Data: 2026-11-23
============================================================
#>

# ============================================
# CONFIGURAÇÕES
# ============================================
$WorkDir = "C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws"
$SourceKey = "C:\Users\Alexandre\Downloads\labsuser.pem"
$KeyName = "vockey-96e3e3ac"
$KeyFile = Join-Path $WorkDir "$KeyName.pem"
$EC2IP = "34.198.14.95"
$UserName = "ubuntu"

# ============================================
# PASSO 1: Verificar se o AWS CLI está instalado
# ============================================
Write-Host "=== PASSO 1: Verificando AWS CLI ===" -ForegroundColor Yellow
$awsPath = "C:\Users\Alexandre\AppData\Local\hermes\tools\python-3.14.9+20261021-win32-x64\Scripts\aws"
if (Test-Path $awsPath) {
    Write-Host "[OK] AWS CLI encontrado em: $awsPath" -ForegroundColor Green
} else {
    Write-Host "[AVISO] AWS CLI não encontrado no caminho padrão." -ForegroundColor Yellow
    Write-Host "Dica: Instale com 'pip install awscli'" -ForegroundColor Yellow
}

# ============================================
# PASSO 2: Baixar a chave SSH do AWS
# ============================================
Write-Host "`n=== PASSO 2: Baixando chave SSH do AWS ===" -ForegroundColor Yellow

$KeyFile = Join-Path $WorkDir "$KeyName.pem"

# Verificar se o arquivo já existe
if (Test-Path $KeyFile) {
    Remove-Item $KeyFile -Force
    Write-Host "[INFO] Arquivo antigo removido: $KeyFile" -ForegroundColor Gray
}

# Tentar baixar via AWS CLI
$DownloadCommand = @"
& "$awsPath" ec2 describe-key-pairs --key-names $KeyName --query "KeyPairs[0].KeyMaterial" --output text > $KeyFile
"@

Write-Host "[INFO] Tentando baixar via AWS CLI..." -ForegroundColor Gray
Invoke-Expression $DownloadCommand

if (Test-Path $KeyFile) {
    $Size = (Get-Item $KeyFile).Length
    Write-Host "[OK] Arquivo baixado: $KeyFile ($Size bytes)" -ForegroundColor Green
    
    # Verificar se é uma chave válida
    $FirstLine = Get-Content $KeyFile -TotalLines 1
    if ($FirstLine -match "BEGIN") {
        Write-Host "[OK] Arquivo é uma chave PEM válida" -ForegroundColor Green
    } else {
        Write-Host "[AVISO] Arquivo pode não ser uma chave PEM válida" -ForegroundColor Yellow
    }
} else {
    Write-Host "[ERRO] Falha ao baixar a chave via AWS CLI" -ForegroundColor Red
    Write-Host "Tentando alternativa..." -ForegroundColor Yellow
}

# ============================================
# PASSO 3: Configurar permissão 600
# ============================================
Write-Host "`n=== PASSO 3: Configurando permissões ===" -ForegroundColor Yellow

if (Test-Path $KeyFile) {
    icacls $KeyFile /grant:r "Alexandre:(R,W)" /inheritance:r 2>&1
    Write-Host "[OK] Permissões configuradas" -ForegroundColor Green
    Write-Host "[INFO] Verificando permissão..." -ForegroundColor Gray
    icacls $KeyFile 2>&1
} else {
    Write-Host "[ERRO] Arquivo não encontrado" -ForegroundColor Red
}

# ============================================
# PASSO 4: Testar SSH
# ============================================
Write-Host "`n=== PASSO 4: Testando conexão SSH ===" -ForegroundColor Yellow

$TestCommand = "ssh -i `"$KeyFile`" -o StrictHostKeyChecking=no -o ConnectTimeout=15 $UserName@$EC2IP"
Write-Host "[INFO] Executando: $TestCommand" -ForegroundColor Gray

Invoke-Expression $TestCommand

# ============================================
# RESUMO
# ============================================
Write-Host "`n=== RESUMO ===" -ForegroundColor Cyan
if (Test-Path $KeyFile) {
    $KeySize = (Get-Item $KeyFile).Length
    Write-Host "Chave configurada: $KeyFile ($KeySize bytes)" -ForegroundColor White
}
Write-Host "Teste SSH realizado: 34.198.14.95" -ForegroundColor White
Write-Host "Se o SSH falhar, verifique:" -ForegroundColor Yellow
Write-Host "1. A chave está correta (fingerprint: be:c7:43:93:a2:86:93:cf:46:98:3d:57:e2:08:ba:73)" -ForegroundColor Gray
Write-Host "2. A chave tem permissão 600" -ForegroundColor Gray
Write-Host "3. A security group permite acesso na porta 22" -ForegroundColor Gray
