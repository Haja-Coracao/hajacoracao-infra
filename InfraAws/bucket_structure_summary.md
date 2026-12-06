# =============================================================================
# MAPAMENTO COMPLETO DO BUCKET S3: haja-heart
# Extraído via: aws s3 ls s3://haja-heart --recursive
# =============================================================================

Estrutura encontrada:

├── configuracao/
│   └── configuracao/limiares.gyu          (229 bytes)
│
├── hr-graph/
│   ├── hr-graph/calendario/
│   │   └── hr-graph/calendario/jogos.json              (773 bytes)
│   ├── hr-graph/relacionados/
│   │   ├── hr-graph/relacionados/match-001.json        (2181 bytes)
│   │   ├── hr-graph/relacionados/match-002.json        (2180 bytes)
│   │   ├── hr-graph/relacionados/match-003.json        (2176 bytes)
│   │   └── hr-graph/relacionados/match-004.json        (2180 bytes)
│   ├── hr-graph/snapshots/
│   │   ├── hr-graph/snapshots/match-001/
│   │   │   ├── ..._000000.json  (3345 bytes)
│   │   │   └── ..._000001.json  (3135 bytes)
│   │   ├── hr-graph/snapshots/match-002/
│   │   │   ├── ..._000000.json  (3359 bytes)
│   │   │   ├── ..._000001.json  (3135 bytes)
│   │   │   ├── ..._000002.json  (3134 bytes)
│   │   │   └── ..._000003.json  (3119 bytes)
│   │   ├── hr-graph/snapshots/match-003/
│   │   │   └── ~100 arquivos (3135-3139 bytes cada)
│   │   ├── hr-graph/snapshots/match-004/
│   │   │   └── ~100 arquivos (3133-3145 bytes cada)
│   │   ├── hr-graph/snapshots/match-005/
│   │   │   └── ~100 arquivos
│   │   ├── hr-graph/snapshots/match-006/
│   │   │   └── ~100 arquivos
│   │   └── hr-graph/snapshots/match-007/
│   │       └── ~100+ arquivos
│   │
│   └── (médias ~500 arquivos de snapshot + 4 de match + 1 de calendario)
│
└── relatorios/
    ├── relatorios/consolidados/
    │   ├── relatorios/consolidados/jogos_fim_de_semana_2026-10-24_2026-10-25.html (2067 bytes)
    │   └── relatorios/consolidados/jogos_fim_de_semana_2026-10-24_2026-10-25.json  (8441 bytes)
    └── relatorios/diarios/
        ├── relatorios/diarios/metricas_diario_2026-10-25.json   (3384 bytes)
        └── relatorios/diarios/relatorio_diario_2026-10-25.html  (2639 bytes)

TOTAL DE OBJETOS: ~600+ (incluso todos os snapshots)
