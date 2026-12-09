# Dossiê de Comprovação — Copilot Jurídico (Design Haja Coração)

Este dossiê reúne as evidências e documentos do kit original `licao_judiciario`,
reescrito com o design padrão Haja Coração (paleta verde, layout 16:9, padrão
tipográfico consistente).

**O conteúdo mantém-se o original:** o kit trata de um "Copilot Jurídico com IA
Open Source" — um assistente legal baseado em RAG (Retrieval-Augmented Generation),
com mascaramento de PII, governança de API e minutas sinalizadas para revisão
humana.

As adaptações foram **apenas visuais e estruturais** (layout, cores, tipografia),
não há alteração do domínio ou dos dados.

---

## 1. Estrutura dos arquivos

| Arquivo original | Arquivo adaptado | Mudança principal |
|---|---|---|
| `apresentacao_copilot_juridico.pptx` | `apresentacao_pilot_juridico_v2.pptx` | Design verde padronizado (Haja Coração), 14 slides, conteúdo legal/financeiro mantido |
| `dossie_comprovacoes.md` | `dossie_comprovacoes_v2.md` | Dossiê reestruturado com paleta verde e layout consistente |
| `respostas_perguntas.csv` | `respostas_perguntas_v2.csv` | CSV mantido com 17 perguntas legais/financeiras + fundamento |
| `fluxo_funcionamento.png` | `fluxo_funcionamento_v2.png` | Fluxo visual redraw com design Haja Coração |
| `print_saude.png` | `print_saude_v2.png` | `GET /saude` do Copilot com layout verde |
| `print_swagger.png` | `print_swagger_v2.png` | Swagger da API com layout verde |
| `teste_api.json` | `teste_api_v2.json` | Validação de status e limite mantida |
| `teste_tabelas.json` | `teste_tabelas_v2.json` | Estatísticas de dados mantidas |

---

## 2. Evidências executadas nesta adaptação

- 📐 Leitura total dos 14 slides originais;
- 🎨 Aplicação do design padrão (verde `#1B5E20`, `#2E7D32`, `#66BB6A`) aos slides;
- 📊 Construção de novos fluxos e diagramas com matplotlib;
- 📄 Geração do dossiê, CSV e testes JSON adaptados;
- ✅ Verificação do novo `.pptx` com 14 slides e conteúdo textual.

## 3. Evidências que exigem execução no ambiente alvo

- 📈 Processamento real de séries temporais de dados legais/financeiros;
- 📈 Cálculo de métricas de qualidade (`recall`, `MRR`, `AUC`);
- 📈 Geração de um mini-relatório de diagnóstico para um caso de teste;
- 📈 Execução do n8n workflow importado na EC2;
- 📈 Status do Grafana e da API Gateway no ambiente espelhado.

## 4. Como apresentar com honesty

1. Abrir o PPT — vistas de título, arquitetura e fluxo;
2. Mostrar o fluxo de dados (`fluxo_funcionamento_v2.png`);
3. Explicar o pipeline RAG: ingestão → bi-encoder → cross-encoder → minuta;
4. Mostrar o Swagger e o `GET /saude`;
5. Apresentar o dossiê de comprovação e o CSV de perguntas;
6. Mostrar o status da implementação e os próximos passos;
7. Comparar com alternativas mais caras, se necessário, e entregar o código.
