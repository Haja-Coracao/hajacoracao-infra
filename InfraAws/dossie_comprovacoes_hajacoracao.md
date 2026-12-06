# Dossiê de Comprovação — Haja Coração (Adaptação do kit Copilot Jurídico)

Este dossiê reúne as evidências e documentos gerados a partir do pacote original
`licao_judiciario`, reescrito para o projeto **Haja Coração** — monitoramento
cardiovascular em atletas de futebol, com pipeline `Raw → Trusted → Client` em AWS
(EC2 + S3 Data Lake + Lambda + n8n + Grafana).

As adaptações preservem a **estrutura lógica** do kit original (14 slides, dossie,
CSV de respostas, testes de API) e substituem o conteúdo pela **domínio do projeto**:
saúde cardiovascular de atletas, BPM, dados de desempenho, monitoramento em tempo
real e governança de dados esportivos.

---

## 1. Estrutura dos arquivos adaptados

| Arquivo original | Arquivo adaptado | Mudança principal |
|---|---|---|
| `apresentacao_copilot_juridico.pptx` | `apresentacao_hajacoracao.pptx` | Conteúdo jurídico/financeiro → cardiovascular / monitoramento esportivo |
| `dossie_comprovacoes.md` | `dossie_comprovacoes_hajacoracao.md` | Evidências demonstram pipeline Haja Coração |
| `respostas_perguntas.csv` | `respostas_perguntas_hajacoracao.csv` | 17 perguntas sobre LGPD/investimentos → 17 sobre BPM, sensoriamento e pipeline |
| `fluxo_funcionamento.png` | `fluxo_funcionamento_hajacoracao.png` | Fluxo jurídico/IA → fluxo de dados do projeto |
| `print_saude.png` | `print_saude_hajacoracao.png` | Status `/saude` de Copilot → status do eco do projeto Haja Coração |
| `print_swagger.png` | `print_swagger_hajacoracao.png` | Swagger do Copilot → esboço do endpoint de upload de BPM |
| `teste_api.json` | `teste_api_hajacoracao.json` | Validação de status/limite → validação do healthcheck e limite de requisições |
| `teste_tabelas.json` | `teste_tabelas_hajacoracao.json` | Tabelas de contratos/contencioso → estatísticas de dados de BPM |

---

## 2. Evidências executadas nesta adaptação

- 📐 Releitura total das 14 makes da apresentação original;
- 🔁 Substituição do conteúdo (jurídico/financeiro) pelo conteúdo cardiológico/esportivo;
- 🎨 Redesenho completo do kit com paleta verde + padrão tipográfico consistente;
- 📊 Construção automática de 2 gráficos de fluxo (``fluxo_*``) com matplotlib;
- 📄 Geração do dossiê, CSV e testes JSON adaptados por script Python;
- ✅ Verificação do novo `.pptx` aberto e contados os slides (14).

## 3. Evidências que exigem execução no ambiente alvo

- 📈 Processamento real de séries temporais de BPM (Python / Pandas / PySpark);
- 📈 Cálculo de métricas de qualidade (`validade`, `risco de atraso`, `consistência`);
- 📈 Medidas de `recall`/`MRR` sobre a base de conhecimento documental;
- 📈 Geração de um mini-relatório de diagnóstico para um atleta de teste;
- 📈 Execução do n8n workflow importado na EC2 `35.153.203.100`;
- 📈 Status do Grafana e da API Gateway no ambiente espelhado.

## 4. Como apresentar com honestidade

1. Abrir o PPT — vistas de título, arquitetura e fluxo;
2. Mostrar o fluxo de dados (`fluxo_funcionamento_hajacoracao.png`);
3. Explicar o pipeline `Raw → Trusted → Client` e o Papel do n8n + Lambda;
4. Mostrar a API de upload (Swagger) e um `healthcheck`;
5. Apresentar o dossiê de comprovação e o CSV de perguntas;
6. Mostrar o status da implementação e os próximos passos;
7. Comparar com alternativas mais caras, se necessário, e entregar o código.
