# Padrão de Design — Haja Coração

Padrão de design unificado para todos os materiais do projeto Haja Coração
(apresentações, diagramas, evidências, documentação). Deve ser seguido sempre que
for gerar algum ativo visual.

---

## 1. Paleta de cores

| Uso | Cor | Código Hex | Contexto |
|---|---|---|---|
| Primária (logo, títulos) | Verde escuro | `#1B5E20` | Cabeçalhos, textos principais, ícones |
| Secundária (acents) | Verde médio | `#2E7D32` | Subtítulos, botões, linhas ativas |
| Acento (destaque, chaves) | Verde claro | `#66BB6A` | Chamadas, ícones secundários, números |
| Fundo claro | Verde menta | `#E8F5E9` | Blocos de conteúdo, fundos de tabelas |
| Fundo neutro | Cinza claro | `#F5F5F5` | Área de conteúdo de slides |
| Texto escuro | Charcoal | `#212121` | Corpo de texto |
| Texto claro | Branco | `#FFFFFF` | Legenda, sobre fundo escuro |
| Acento quente | Lilás | `#CE93D8` | Avisos, pendências, risco |
| Acento quente | Vermelho | `#C62828` | Alerta crítico, bloqueio |

> Motivo visual: o coração e o futebol. Verde = saúde, energia, campo.

---

## 2. Tipografia

| Elemento | Fonte | Tamanho | Pesos |
|---|---|---|---|
| Título do slide | Calibri (ou Arial fallback) | 32–36 pt | Bold |
| Título secundário | Calibri | 24–28 pt | Bold |
| Texto corpo | Calibri | 16–18 pt | Regular |
| Legenda / nota | Calibri | 11–12 pt | Regular |
| Rótulos (tabelas) | Calibri | 12–14 pt | Bold |
| Código / métrica | Consola (Consolas) | 10–12 pt | Bold |

> Preferência: Calibri (Word/PowerPoint padrão). Em produção, Arial ou Inter.

---

## 3. Grid e espaçamento

- Margens laterais: 0,6" (15 mm) de cada lado nos slides 16:9;
- Grid de 8px base;
- Espaçamento entre blocos: 12–16 px;
- Preenchimento interno das caixas de texto: 12 px;
- Padding dos cabeçalhos: 14 px;
- Linhas de separação: 1px, cor neutra ou degradê.

---

## 4. Layout dos slides

### Slide 1 — Capa
```
┌──────────────────────────────────────────────┐
│  ♥ Haja Coração  ●  3CCO  ●  SPTECH SCHOOL  │
│                                              │
│   Monitoramento Cardiovascular em           │
│   Jogadores de Futebol                       │
│                                              │
│   Projeto de Pesquisa e Inovação             │
│   Infraestrutura AWS                        │
│                                              │
│   [green circle] [soccer ball with ECG]      │
└──────────────────────────────────────────────┘
```

- Fundo: cinza claro (`#F5F5F5`) ou branco;
- Título principal: 40 pt, verde escuro;
- Subtítulo: 20 pt, texto escuro;
- Rodapé: 14 pt, laranja verde, centralizado;
- Elementos decorativos: círculo verde + bola de futebol com linha ECG (vermelha).

### Slide 2 — Contexto / Desafio
- Título: 28 pt, verde escuro;
- Card principal: fundo branco, borda `1px solid #2E7D32`, padding 16px;
- Checklist: bullets com tick verde;
- Icones: emoji ⚽, ❤️, 📊 no lado direito.

### Slide 3 — Arquitetura
- Title: 28 pt;
- Diagrama: shapes (EC2, S3, Lambda, Grafana, n8n), conectados por linhas;
- Cores: verde escuro = serviço, verde claro = dados, cinza = etapas.

### Slide 4 — Segurança e privacidade
- Título: 28 pt;
- Painéis: 2 colunas, cada card com ícone e texto;
- Badge: "Dados falsificados" "PII mascarado".

### Slide 5 — Pipeline de ingestão
- Fluxograma horizontal (ingestão → S3 Raw);
- Etapas numeradas, setas vermelhas/verdes.

### Slide 6 — Processamento (Lambda)
- Duas colunas: Raw→Trusted e Trusted→Client;
- Cada uma com bloco, seta, bloco de destino.

### Slide 7 — Automatização (n8n)
- Logotipo placeholder (n8n) e EC2 com Docker;
- Fluxo de workflow base (trigger, operation, condition, wait, output).

### Slide 8 — Qualidade de dados
- Métrica: validade, consistência, cobertura;
- Frequência, retenção, rastreabilidade;
- Tabela de categorias de dados (básico, processado, final).

### Slide 9 — API e endpoints
- Swagger-like: endpoint, método, body, resposta;
- Exemplo: PUT `/hmg/{bucket}` → 201.

### Slide 10 — Status de implementação
- Tabela: componente | estado | comprovação;
- Status: Vermelho, Amarelo, Verde, Azul (pendente);
- Código:`+`.

### Slide 11 — Comprovações executadas
- Checklist com emojis + 4–6 evidências principais;
- Nota de pendências.

### Slide 12 — Próximos passos (roadmap)
- 3 fases: curto, médio, longo;
- Itens com checkboxes `[ ]`;

### Slide 13 — Roteiro da apresentação
- 7 passos ordenados, com setas;
- Duração estimada (min) por iten.

### Slide 14 — Agradecimento / Contato
- "Obrigado" + logo + badges de equipe;
- Links: GitHub, EC2, Grafana, n8n, docs.
```

---

## 5. Componentes visuais e ícones

| Icones | Estilo |
|---|---|
| Coração | Verde escuro, fill `#1B5E20` |
| Futebol | Verde corpo, linhas brancas, ECG amarelo/vermelho |
| Folhas | Verde claro, outline |
| Código | Monospace, verde escuro |
| Relógio | Azul, outline |
| Setas | Verde `#2E7D32` |
| Figuras de serviço (EC2, S3) | Verde claro, outline |

### Símbolos de estado

| Cor | Significado |
|---|---|
| Verde | Implementado / OK |
| Amarelo | Em andamento / pendente |
| Vermelho | Parado / bloqueado / crítico |
| Azul | Informação / próximo |
| Lilás | Risco / revisão necessária |

---

## 6. Papéis de texto

- `📝` = nota da equipe
- `⚠️` = alerta
- `✅` = comprovado
- `⏳` = pendente
- `🔄` = em andamento
- `📊` = métrica
- `🔗` = referência

---

## 7. Componentes gráficos (fluxo)

- Evento: círculo, cor primária;
- Processo: retângulo arredondado (`roundRect`), cor secundária;
- Decisão: losango, cor laranja/vermelha;
- Armazenamento: retângulo, cor cinza claro;
- Acesso/Serviço: paralelogramo, cor verde;
- Setas: 2px, cor primária ou cinza.

---

## 8. Checklist de qualidade (QA)

- [ ] Título único e sem abreviações não documentadas;
- [ ] Texto em PT-BR, sem gíria;
- [ ] Nenhum dado real de atletas exposto;
- [ ] Cores seguem a paleta;
- [ ] Tipografia consistente;
- [ ] Margens respeitadas;
- [ ] Dados fictícios / de teste;
- [ ] Verificar que não há "Copilot Jurídico" no PPTX;
- [ ] Verificar que o `.pptx` abre sem erros.

---

## 9. Paleta de gradiente (degradê)

```
#1B5E20 → #2E7D32 → #66BB6A
```

- Usar apenas para fundo de banner na capa e no rodapé arredondado.

---

## 10. Exemplo de bloco

| Campo | Conteúdo |
|---|---|
| Cor de fundo | `#F1F8E9` |
| Borda esquerda | `4px solid #2E7D32` |
| Padding | `14px 16px` |
| Título | `18pt Bold #1B5E20` |
| Corpo | `14pt #424242` |
| Margem externa | `8px` |
