# =====================================================================
# SCRIPT FINAL - APENAS ENVIA O ARQUIVO QUE VOCÊ JÁ CRIOU
# =====================================================================

$IP_SERVIDOR = "34.198.14.95"
$CHAVE_PEM = ".\chave-coracao.pem"
$USUARIO = "ubuntu"
$CONTAINER = "n8n-n8n-1"

Write-Host "=== [1/2] Enviando arquivo para o servidor ===" -ForegroundColor Cyan
scp -o StrictHostKeyChecking=no -i $CHAVE_PEM .\fluxo_telegram.json "${USUARIO}@${IP_SERVIDOR}:/home/ubuntu/"

$comandos_remotos = @"
echo '>>> Importando fluxo...'
sudo docker cp /home/ubuntu/fluxo_telegram.json ${CONTAINER}:/home/node/.n8n/fluxo.json
sudo docker exec -u node $CONTAINER n8n import:workflow --input=/home/node/.n8n/fluxo.json

rm -f /home/ubuntu/fluxo_telegram.json

echo '>>> Reiniciando o n8n...'
sudo docker restart $CONTAINER
"@

Write-Host "`n[2/2] Executando no servidor..." -ForegroundColor Yellow
ssh -o StrictHostKeyChecking=no -i $CHAVE_PEM "${USUARIO}@${IP_SERVIDOR}" $comandos_remotos

Write-Host "`n✅ Finalizado com sucesso!" -ForegroundColor Green