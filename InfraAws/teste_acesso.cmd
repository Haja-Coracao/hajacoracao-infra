<# ============================================
ERRO CORRIGIDO: Terraform 5.x não aceita session_token no provider,
use variáveis de ambiente AWS_SESSION_TOKEN
============================================ #>
cd /c/Users/Alexandre/Desktop/hajacoracao-infra/InfraAws

echo "=== 1. Verificando permissão do .pem ==="
ls -la vockey-96e3e3ac.pem 2>&1

echo ""
echo "=== 2. Gerando chave SSH corretamente ==="
ssh-keygen -t rsa -b 2048 -f vockey-96e3e3ac.pem -N "" 2>&1

echo ""
echo "=== 3. Configurando permissão 600 ==="
icacls vockey-96e3e3ac.pem /grant:r "Alexandre:(R,W)" /inheritance:r 2>&1
icacls vockey-96e3e3ac.pem /remove "BUILTIN\USERS" 2>&1

echo ""
echo "=== 4. Verificando permissões ==="
icacls vockey-96e3e3ac.pem 2>&1

echo ""
echo "=== 5. Testando SSH ==="
ssh -i vockey-96e3e3ac.pem -o StrictHostKeyChecking=no ubuntu@34.198.14.95 2>&1
