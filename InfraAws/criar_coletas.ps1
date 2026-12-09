$BUCKET = "haja-heart"
$PASTA = "hr-graph/snapshots/match-001/"
$PastaAtual = (Get-Location).Path

function Enviar-Coleta($dataStr, $sequencia, $jsonPlayers) {
    $ano = $dataStr.Substring(0, 4)
    $mes = $dataStr.Substring(4, 2)
    $dia = $dataStr.Substring(6, 2)
    $dataFormatada = "$ano-$mes-$dia"
    $seqInt = [int]$sequencia
    $seqFormatada = "{0:D6}" -f $seqInt
    $nomeArquivo = "${dataStr}T120000_${seqFormatada}.json"
    $caminhoLocal = Join-Path $PastaAtual $nomeArquivo
    
    $json = @"
{
  "match_id": "match-001",
  "sequence": $seqInt,
  "timestamp": "${dataFormatada}T12:00:00.000000+00:00",
  "players": $jsonPlayers,
  "connections": []
}
"@
    [System.IO.File]::WriteAllText($caminhoLocal, $json, [System.Text.Encoding]::UTF8)
    Write-Host "Enviando $nomeArquivo..."
    aws s3 cp "$caminhoLocal" "s3://$BUCKET/$PASTA$nomeArquivo"
    Remove-Item $caminhoLocal -Force
}

# 11 Jogadores (Joao sem acento para evitar problemas de encoding)
$atletas = @(
    @{ id="p1"; nome="Carlos Silva"; pos="Atacante"; hrBase=198 },
    @{ id="p2"; nome="Joao Souza"; pos="Meio-Campo"; hrBase=195 }, 
    @{ id="p3"; nome="Pedro Lima"; pos="Zagueiro"; hrBase=175 }, 
    @{ id="p4"; nome="Lucas Rocha"; pos="Goleiro"; hrBase=172 }, 
    @{ id="p5"; nome="Mateus Alves"; pos="Lateral"; hrBase=170 }, 
    @{ id="p6"; nome="Rafael Costa"; pos="Volante"; hrBase=168 }, 
    @{ id="p7"; nome="Bruno Dias"; pos="Atacante"; hrBase=165 }, 
    @{ id="p8"; nome="Thiago Nunes"; pos="Zagueiro"; hrBase=120 }, 
    @{ id="p9"; nome="Andre Oliveira"; pos="Meio-Campo"; hrBase=110 }, 
    @{ id="p10"; nome="Felipe Santos"; pos="Lateral"; hrBase=90 }, 
    @{ id="p11"; nome="Gustavo Lima"; pos="Atacante"; hrBase=85 } 
)

# Limpa o S3
Write-Host "=== LIMPANDO S3 ===" -ForegroundColor Yellow
$arquivosAntigos = aws s3 ls "s3://$BUCKET/$PASTA" | ForEach-Object { $_.Split()[-1] }
foreach ($arq in $arquivosAntigos) {
    if ($arq -match "20261208|20261209") { aws s3 rm "s3://$BUCKET/$PASTA$arq" }
}

# Dia 08 (30 arquivos)
Write-Host "=== DIA 08/12 (30 arquivos) ===" -ForegroundColor Cyan
for ($i = 1; $i -le 30; $i++) {
    $playersList = @()
    foreach ($a in $atletas) {
        $hrVar = $a.hrBase + (Get-Random -Minimum -2 -Maximum 2) 
        $pJson = "{`"id`":`"$($a.id)`",`"device_id`":`"wearable-01`",`"name`":`"$($a.nome)`",`"position`":`"$($a.pos)`",`"hr`":$hrVar,`"temperature_c`":36.5,`"latitude`":-23.55,`"longitude`":-46.63,`"altitude_m`":760,`"x`":50,`"y`":50}"
        $playersList += $pJson
    }
    $playersJsonFinal = "[" + ($playersList -join ",") + "]"
    Enviar-Coleta "20261208" $i $playersJsonFinal
}

# Dia 09 (30 arquivos)
Write-Host "=== DIA 09/12 (30 arquivos) ===" -ForegroundColor Cyan
for ($i = 1; $i -le 30; $i++) {
    $playersList = @()
    foreach ($a in $atletas) {
        $hrVar = $a.hrBase + (Get-Random -Minimum -2 -Maximum 2)
        $pJson = "{`"id`":`"$($a.id)`",`"device_id`":`"wearable-01`",`"name`":`"$($a.nome)`",`"position`":`"$($a.pos)`",`"hr`":$hrVar,`"temperature_c`":36.5,`"latitude`":-23.55,`"longitude`":-46.63,`"altitude_m`":760,`"x`":50,`"y`":50}"
        $playersList += $pJson
    }
    $playersJsonFinal = "[" + ($playersList -join ",") + "]"
    Enviar-Coleta "20261209" $i $playersJsonFinal
}

Write-Host "`n✅ 60 arquivos enviados (330 leituras por dia)!" -ForegroundColor Green