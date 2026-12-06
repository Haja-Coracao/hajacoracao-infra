<#
.SYNOPSIS
  Script de diagnóstico do n8n (Haja Coração)
.DESCRIPTION
  Verifica e corrige:
  1. Permissão do arquivo .pem (SSH)
  2. Conexão SSH com a EC2
  3. Status do n8n na EC2
  4. Verificação de rede / DNS
.NOTES
  Execute no PowerShell (administrador se necessário)
#>

param([string]$AWS_IP="34.198.14.95",[string]$PemFile="vockey-96e3e3ac.pem")

Write-Host ""
Write-Host "============================================"
Write-Host "  🐳 DIAGNÓSTICO - Haja Coração (n8n)"
Write-Host "============================================"
Write-Host ""

Write-Host "[1/5] Verificando permissão do arquivo .pem..."
if (Test-Path $PemFile) {
    Write-Host "   ✅ Arquivo encontrado" -ForegroundColor Green
    icacls $PemFile /reset /T | Out-Null
    icacls $PemFile /grant:r "$env:USERNAME:(R,W)" /inheritance:r | Out-Null
    Write-Host "   ✅ Permissões corrigidas" -ForegroundColor Green
} else {
    Write-Host "   ❌ Arquivo não encontrado" -ForegroundColor Red
}
Write-Host ""

Write-Host "[2/5] Testando SSH com $AWS_IP..."
$sshResult = ssh -i $PemFile -o StrictHostKeyChecking=no -o BatchMode=yes ubuntu@$AWS_IP echo "SSH_OK" 2>&1
if ($sshResult -like "*SSH_OK*") {
    Write-Host "   ✅ Conectado com sucesso!" -ForegroundColor Green
    $sshConnected = $true
} else {
    Write-Host "   ❌ Falha na conexão SSH" -ForegroundColor Red
    $sshConnected = $false
}
Write-Host ""

if ($sshConnected) {
    Write-Host "[3/5] Verificando n8n na EC2..."
    $n8nResult = ssh -i $PemFile -o StrictHostKeyChecking=no ubuntu@$AWS_IP << 'SSHEOF'
echo "== Docker containers =="
docker ps --format "table {{.Names}}|{{.Image}}|{{.Ports}}"
echo "== Portas (5678) =="
netstat -tlnp 2>/dev/null | findstr LISTENING 2>&1 | findstr 5678 || echo "Port 5678: NÃO ENCONTRADA"
echo "== Processos n8n =="
ps aux | grep -i n8n | grep -v grep || echo "Nenhum processo n8n"
echo "== Logs (últimos 30) =="
docker logs --tail=30 $(docker ps -q --filter "name=n8n") 2>&1
SSHEOF
    $n8nResult -split "`n" | ForEach-Object {
        if ($_ -match "5678|Up|Down|n8n|Docker|Port") {
            Write-Host "   $_" -ForegroundColor Gray
        }
    }
    if ($n8nResult -like "*Up*" -or $n8nResult -like "*n8n*") {
        Write-Host "   ✅ n8n está rodando!" -ForegroundColor Green
    } else {
        Write-Host "   ⚠️ n8n não está rodando" -ForegroundColor Yellow
    }
}
Write-Host "[4/5] Verificando rede..."
$pinger = ping -n 2 $AWS_IP 2>&1
if ($pinger -match "Treinamento") {
    Write-Host "   ✅ EC2 acessível" -ForegroundColor Green
} else {
    Write-Host "   ❌ EC2 não responde ao ping" -ForegroundColor Red
}
try {
    $n8nTest = Invoke-WebRequest -Uri "http://$AWS_IP:5678" -TimeoutSec 5 -ErrorAction Stop
    Write-Host "   ✅ N8n respondendo!" -ForegroundColor Green
} catch {
    Write-Host "   ❌ N8n não está respondendo!" -ForegroundColor Red
}
Write-Host "[5/5] Resumo final..."
if ($sshConnected) {
    Write-Host "📊 STATUS: Tudo OK" -ForegroundColor Green
} else {
    Write-Host "📊 STATUS: SSH falhou" -ForegroundColor Red
}
