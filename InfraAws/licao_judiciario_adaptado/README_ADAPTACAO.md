# Adaptação do kit licao_judiciario para Haja Coração

Este diretório (`licao_judiciario_adaptado`) contém a adaptação completa do pacote
original `licao_judiciario` para o projeto **Haja Coração** — monitoramento
cardiovascular em atletas de futebol.

---

## O que foi feito

### 1. Leitura e análise dos arquivos originais

Foram lidos e compreendidos:

| Arquivo original | Conteúdo analisado |
|---|---|
| `apresentacao_copilot_juridico.pptx` | 14 slides, estrutura, cores, fontes, posicionamento |
| `dossie_comprovacoes.md` | Estrutura do dossiê de evidências |
| `respostas_perguntas.csv` | 17 perguntas com documento e fundamento |
| `fluxo_funcionamento.png` | Fluxo de funcionamento visual |
| `print_saude.png` | Resposta de `/saude` |
| `print_swagger.png` | Documentação Swagger da API |
| `teste_api.json` | Teste de status e limite de requisições |
| `teste_tabelas.json` | Tabelas com dados (contratos, contencioso) |

### 2. Novos arquivos gerados (todo o conteúdo adaptado)

| Arquivo | Descrição |
|---|---|
| `apresentacao_hajacoracao.pptx` | **Apresentaçãoção com 15 slides** — design verde padronizado, 16:9 |
| `dossie_comprovacoes_hajacoracao.md` | Dossiê de comprovação adaptado |
| `respostas_perguntas_hajacoracao.csv` | 17 perguntas sobre BPM, dados esportivos e pipeline |
| `fluxo_funcionamento_hajacoracao.png` | Diagrama de fluxo completo (matplotlib) |
| `print_saude_hajacoracao.png` | Healthcheck `/saude` do pipeline Haja Coração |
| `print_swagger_hajacoracao.png` | Documentação Swagger-style da API |
| `teste_api_hajacoracao.json` | Teste de status e limites do pipeline |
| `teste_tabelas_hajacoracao.json` | Tabelas de dados de BPM |
| `DESIGN_SYSTEM_HAJACORACAO.md` | **Padrão de design** — paleta, tipografia, grid, componentes |

### 3. Padrão de design padronizado

A paleta de cores usada é:
- Verde escuro `#1B5E20` — títulos, destaques principais
- Verde médio `#2E7D32` — botões, linhas ativas
- Verde claro `#66BB6A` — acentos, chamadas
- Fundo claro `#F5F5F5` — área de conteúdo
- Cinza `/F5F5F` — textos secundários

Tipografia: Calibri (fallback Arial/Inter), com escala hierárquica de tamanhos:
- Títulos: 30-36 pt, Bold
- Subtítulos: 24-28 pt, Bold
- Corpo: 16-18 pt, Regular
- Legenda: 11-12 pt, Regular

### 4. Slides da apresentação

| # | Slide | Conteúdo |
|---|---|---|
| 1 | Capa | "Haja Coração" + código 3CCO + SPTECH SCHOOL |
| 2 | Contexto | Desafios e KPIs do monitoramento cardiovascular |
| 3 | O Problema | 5 dificuldades identificadas |
| 4 | Objetivo | Proposta "De sensor → confiança → decisão" |
| 5 | Arquitetura | EC2, S3, Lambda, Grafana, Kali, n8n |
| 6 | Segurança | Proteção de dados fisiológicos |
| 7 | Ingestão | 4 etapas do pipeline |
| 8 | Lambda | Processamento Raw→Trusted→Client |
| 9 | n8n | Automação e orquestração |
| 10 | Qualidade | Métricas de completude, validade, consistência |
| 11 | API | Endpoints e segurança |
| 12 | Status | Implementação vs. pendências |
| 13 | Comprovações | Evidências do pipeline |
| 14 | Próximos passos | 3 fases: curto, médio, longo |
| 15 | Fechamento | Contatos e acesso |

---

## Como usar

### Para a apresentação

```bash
# Abrir no PowerPoint / Google Slides / LibreOffice
apresentacao_hajacoracao.pptx
```

### Para o dossiê de evidências

```bash
dossie_comprovacoes_hajacoracao.md
```

### Para o CSV de perguntas

```bash
respostas_perguntas_hajacoracao.csv
```

### Para o fluxo de dados

```bash
fluxo_funcionamento_hajacoracao.png  # ou PDF do fluxo
```

### Para o Swagger

```bash
print_swagger_hajacoracao.png
```

### Para o healthcheck

```bash
print_saude_hajacoracao.png
```

---

## Dependências

- `python-pptx` (≥ 0.6.18) — para gerar o PPTX
- `matplotlib` (≥ 3.5) — para gerar os diagramas
- `Pillow` — para verificar imagens

---

## Créditos

Adaptação para o projeto **Haja Coração** (3CCO, SPTECH SCHOOL).
A estrutura original veio do kit `licao_judiciario`.
