# =====================================================================
# SCRIPT PARA CRIAR E ENVIAR ARQUIVO DE TESTE PARA O S3 (CORRIGIDO)
# =====================================================================

$BUCKET = "haja-heart"
$PASTA = "hr-graph/snapshots/match-001/"
$NOME_ARQUIVO = "20261207T100000_000001.json"
# Pega o caminho absoluto da pasta atual
$DIRETORIO_ATUAL = (Get-Location).Path
$ARQUIVO_LOCAL = Join-Path $DIRETORIO_ATUAL $NOME_ARQUIVO

Write-Host "=== [1/3] Criando arquivo JSON de teste ===" -ForegroundColor Cyan

$jsonContent = @"
{
  "match_id": "match-001",
  "sequence": 0,
  "timestamp": "2026-12-07T10:00:00.000000+00:00",
  "players": [
    {
      "id": "gk",
      "device_id": "wearable-01",
      "name": "Goleiro Teste",
      "position": "Goleiro",
      "hr": 185,
      "temperature_c": 28.6,
      "latitude": -23.55,
      "longitude": -46.63,
      "altitude_m": 761.0,
      "x": 3.82,
      "y": 47.4
    }
  ],
  "connections": []
}
"@

# Escreve o arquivo e FORÇA a gravação no disco (Flush)
$stream = [System.IO.File]::CreateText($ARQUIVO_LOCAL)
$stream.Write($jsonContent)
$stream.Close() 
# O .Close() acima garante que o arquivo está 100% salvo no disco antes do próximo comando

if (Test-Path $ARQUIVO_LOCAL) {
    Write-Host "✅ Arquivo criado: $ARQUIVO_LOCAL" -ForegroundColor Green
} else {
    Write-Host "❌ Falha ao criar o arquivo local." -ForegroundColor Red
    exit
}

Write-Host "`n=== [2/3] Enviando para o S3 ===" -ForegroundColor Yellow
# Usando o caminho absoluto para evitar erros
aws s3 cp "$ARQUIVO_LOCAL" "s3://$BUCKET/$PASTA$NOME_ARQUIVO"

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Upload realizado com sucesso!" -ForegroundColor Green
    Write-Host "Destino: s3://$BUCKET/$PASTA$NOME_ARQUIVO" -ForegroundColor Cyan
} else {
    Write-Host "`n❌ Erro no upload. Verifique se o AWS CLI está configurado." -ForegroundColor Red
}

Write-Host "`n=== [3/3] Limpando arquivo local ===" -ForegroundColor Yellow
if (Test-Path $ARQUIVO_LOCAL) {
    Remove-Item $ARQUIVO_LOCAL -Force
    Write-Host "✅ Limpeza concluída!" -ForegroundColor Green
}