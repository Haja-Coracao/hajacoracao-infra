<#
.SYNOPSIS
  Script para corrigir permissões do arquivo .pem e testar SSH
.DESCRIPTION
  Esse script:
  1. Verifica a permissão do arquivo .pem
  2. Fixa as permissões para 600 (apenas dono leitura/escrita)
  3. Teste a conexao SSH
  4. Verifica se o n8n está rodando
.NOTES
  Execute no PowerShell como Administrador
#>

param(
    [string]$PemFile = "vockey-96e3e3ac.pem",
    [string]$EC2_IP = "34.198.14.95",
    [string]$User = "ubuntu"
)

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "     🔑 CORREÇÃO DE PERMISSÕES DO PEM" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# 1. VERIFICAR O ARQUIVO
Write-Host "[1/4] Verificando arquivo .pem..." -ForegroundColor Yellow
if (Test-Path $PemFile) {
    Write-Host "   ✅ Arquivo encontrado" -ForegroundColor Green
} else {
    Write-Host "   ❌ Arquivo não encontrado" -ForegroundColor Red
    exit
}

# 2. CORRIGIR PERMISSÕES
Write-Host "[2/4] Corrigindo permissões do arquivo..." -ForegroundColor Yellow

# Resetar ACLs
icacls $PemFile /reset 2>&1 | Out-Null

# Remover acesso de grupo e outros
icacls $PemFile /remove "BUILTIN\USERS" 2>&1 | Out-Null
icacls $PemFile /remove "BUILTIN\Administrators" 2>&1 | Out-Null
icacls $PemFile /remove "$env:COMPUTERNAME\Users" 2>&1 | Out-Null

# Dar permissão somente ao usuário
icacls $PemFile /grant:r "$env:USERNAME:(R,W)" /inheritance:r 2>&1 | Out-Null

# Verificar
Write-Host "   🔐 Permissões atuais:" -ForegroundColor Gray
icacls $PemFile 2>&1

# Forçar 600 (apenas dono)
icacls $PemFile /grant:r "$env:USERNAME:(R,W)" /inheritance:r 2>&1 | Out-Null
icacls $PemFile 2>&1

Write-Host "   ✅ Permissões corrigidas" -ForegroundColor Green
Write-Host ""

# 3. TESTAR SSH
Write-Host "[3/4] Testando conexão SSH..." -ForegroundColor Yellow
$sshResult = ssh -i $PemFile -o StrictHostKeyChecking=no -o BatchMode=yes ubuntu@$AWS_IP echo "SSH_OK" 2>&1

if ($sshResult -like "*SSH_OK*") {
    Write-Host "   ✅ Conexão SSH bem-sucedida!" -ForegroundColor Green
    $sshConnected = $true
} else {
    Write-Host "   ❌ Falha na conexão SSH" -ForegroundColor Red
    Write-Host "   Erro: $sshResult" -ForegroundColor Red
    $sshConnected = $false
}

Write-Host ""

# 4. VERIFICAR N8N
if ($sshConnected) {
    Write-Host "[4/4] Verificando n8n na EC2..." -ForegroundColor Yellow
    $n8nResult = ssh -i $PemFile -o StrictHostKeyChecking=no ubuntu@$AWS_IP << 'SSHEOF'
echo "=== Docker containers ==="
docker ps --format "table {{.Names}}|{{.Image}}|{{.Ports}}" 2>&1
echo ""
echo "=== Porta 5678 ==="
netstat -tlnp 2>/dev/null | findstr LISTENING 2>&1 | findstr 5678 || echo "Port 5678: NÃO ENCONTRADA"
echo ""
echo "=== Processos n8n ==="
ps aux | grep -i n8n | grep -v grep 2>&1 || echo "Nenhum processo n8n"
echo ""
echo "=== Logs do n8n ==="
docker logs --tail=20 $(docker ps -q --filter "name=n8n") 2>&1
SSHEOF

    $n8nResult -split "`n" | ForEach-Object {
        if ($_ -match "5678|Up|Down|n8n|Docker|Port|logs") {
            Write-Host "   $_" -ForegroundColor Gray
        }
    }

    if ($n8nResult -like "*Up*" -or $n8nResult -like "*5678*") {
        Write-Host "   ✅ N8n está rodando!" -ForegroundColor Green
        Write-Host "   🌐 Acesse: http://$AWS_IP:5678" -ForegroundColor Cyan
    } else {
        Write-Host "   ⚠️ N8n não encontrado ou não está rodando" -ForegroundColor Yellow
    }
} else {
    Write-Host "[4/4] Pulhando verificação do n8n (SSH falhou)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "📊 RESUMO" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
if ($sshConnected) {
    Write-Host "   ✅ Permissões: OK" -ForegroundColor Green
    Write-Host "   ✅ SSH: Conectado" -ForegroundColor Green
    Write-Host "   🌐 N8N: http://$AWS_IP:5678" -ForegroundColor Cyan
} else {
    Write-Host "   ⚠️ Problemas detectados. Verifique os erros acima." -ForegroundColor Red
}
