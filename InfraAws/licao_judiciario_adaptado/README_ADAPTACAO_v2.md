# README — Pilot Jurídico (Design Haja Coração)

Este diretório contém a adaptação do pacote original `licao_judiciario` para o
projeto Haja Coração, **aplicando o design padrão** (verde, 16:9, layout
consistente) **mantendo o conteúdo original**.

## O que há aqui

### Apresentação
- `apresentacao_pilot_juridico_v2.pptx` — 14 slides sobre "Copilot Jurídico com
  IA Open Source", com design verde padronizado e conteúdo legal/financeiro.

### Evidências
- `dossie_comprovacoes_v2.md` — Dossiê de comprovação com estrutura verde.
- `respostas_perguntas_v2.csv` — 17 perguntas com fonte e fundamento (jurídico/financeiro).
- `teste_api_v2.json` — Teste de status e limite.
- `teste_tabelas_v2.json` — Estatísticas de dados.

### Fluxos e diagramas
- `fluxo_funcionamento_v2.png` — Fluxo completo do pipeline.
- `print_saude_v2.png` — Healthcheck `/saude`.
- `print_swagger_v2.png` — Documentação Swagger da API.

### Design
- `DESIGN_SYSTEM_HAJACORACAO.md` — Padrão de design: paleta, tipografia, grid.

## Dependências

- `python-pptx` (≥ 0.6.18) — para gerar o PPTX
- `matplotlib` (≥ 3.5) — para gerar os diagramas
- `Pillow` — para verificar imagens

## Como usar

```bash
# Abrir a apresentação
apresentacao_pilot_juridico_v2.pptx

# Ler o dossiê
dossie_comprovacoes_v2.md

# Ver o fluxo
fluxo_funcionamento_v2.png

# Ver o healthcheck
print_saude_v2.png

# Ver o Swagger
print_swagger_v2.png
```

## Créditos

Adaptação para o projeto **Haja Coração** (3CCO, SPTECH SCHOOL).
O conteúdo original veio do kit `licao_judiciario`.
A estrutura visual foi padronizada com o design Haja Coração.
