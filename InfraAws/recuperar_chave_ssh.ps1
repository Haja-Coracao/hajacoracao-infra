<#
============================================================
SCRIPT: Recuperar Chave SSH do Terraform State
============================================================
Objetivo: Extrair chave privada do terraform.tfstate e criar .pem
Data: 2026-11-23
============================================================
#>

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " RECUPERAÇÃO DE CHAVE SSH - EC2 Haja Coração" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# ============================================
# PASSO 1: Verificar terraform.tfstate
# ============================================
$WorkDir = "C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws"
$StateFile = Join-Path $WorkDir "terraform.tfstate"
$KeyFile = Join-Path $WorkDir "vockey-96e3e3ac.pem"

if (-not (Test-Path $StateFile)) {
    Write-Host "[ERRO] Arquivo terraform.tfstate não encontrado!" -ForegroundColor Red
    Write-Host "Execute o script em: C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws"
    exit
}

Write-Host "[OK] Arquivo terraform.tfstate encontrado" -ForegroundColor Green
$StateSize = (Get-Item $StateFile).Length
Write-Host "Arquivo: $StateSize bytes" -ForegroundColor Gray

# ============================================
# PASSO 2: Ler e extrair chave privada
# ============================================
Write-Host "`n=== PASSO 2: Extraindo chave privada ===" -ForegroundColor Yellow

# Usar Python para ler o JSON e extrair a chave
$PythonScript = @"
import json
import sys

with open('$StateFile', 'r') as f:
    state = json.load(f)

for r in state.get('resources', []):
    if r.get('type') == 'tls_private_key':
        private_key = r.get('instances', [{}])[0].get('attributes', {}).get('private_key_pem', '')
        if private_key and private_key.startswith('-----BEGIN'):
            with open('$KeyFile', 'w') as f:
                f.write(private_key)
            print(f"CHAVE_ENCONTRADA")
            print(f"Tamanho: {{len(private_key)}} caracteres")
        else:
            print("CHAVE_NAO_ENCONTRADA")
        break
"@

# Executar Python
$PythonPath = "C:\Users\Alexandre\AppData\Local\hermes\tools\python-3.14.9+20261021-win32-x64\python3.exe"
$Result = Invoke-Expression "& `"$PythonPath`" -c `$PythonScript" 2>&1

Write-Host $Result

if (Test-Path $KeyFile) {
    $Size = (Get-Item $KeyFile).Length
    Write-Host "[OK] Chave salva: $KeyFile ($Size bytes)" -ForegroundColor Green
} else {
    Write-Host "[ERRO] Falha ao gerar a chave" -ForegroundColor Red
    exit
}

# ============================================
# PASSO 3: Configurar permissão 600
# ============================================
Write-Host "`n=== PASSO 3: Configurando permissões ===" -ForegroundColor Yellow

icacls $KeyFile /remove "BUILTIN\USERS" 2>&1 | Out-Null
icacls $KeyFile /remove "BUILTIN\US" 2>&1 | Out-Null
icacls $KeyFile /remove "Everyone" 2>&1 | Out-Null
icacls $KeyFile /remove "Administrators" 2>&1 | Out-Null

icacls $KeyFile /grant:r "Alexandre:(R,W)" /inheritance:r 2>&1
Write-Host "[OK] Permissões configuradas" -ForegroundColor Green

Write-Host "[INFO] Verificando ACLs..." -ForegroundColor Gray
icacls $KeyFile 2>&1

# ============================================
# PASSO 4: Teste SSH
# ============================================
Write-Host "`n=== PASSO 4: Testando conexão SSH ===" -ForegroundColor Yellow

$TestCmd = "ssh -i `"$KeyFile`" -o StrictHostKeyChecking=no -o ConnectTimeout=15 ubuntu@34.198.14.95"
Write-Host "[INFO] Executando: $TestCmd" -ForegroundColor Gray
Invoke-Expression $TestCmd

# ============================================
# RESUMO
# ============================================
Write-Host "`n=== RESUMO ===" -ForegroundColor Cyan
Write-Host "Arquivo: $KeyFile" -ForegroundColor White
Write-Host "Permissões: (Somente Alexandre)" -ForegroundColor White
Write-Host "Teste SSH realizado: 34.198.14.95" -ForegroundColor White
