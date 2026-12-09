import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

GREEN_DARK = '#1B5E20'
GREEN_MED = '#2E7D32'
GREEN_LIGHT = '#66BB6A'
BG_LIGHT = '#F5F5F5'
TEXT_DARK = '#212121'
WHITE = '#FFFFFF'
BLUE = '#1565C0'
LILAC = '#CE93D8'
RED = '#C62828'
YELLOW = '#F9A825'
ORANGE = '#E65100'

# ============ SWAGGER-STYLE API DOCUMENTATION ============
fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')
ax.set_facecolor(BG_LIGHT)

# Title
ax.add_patch(FancyBboxPatch((0.2, 8.3), 15.6, 0.7, boxstyle="round,pad=0.05",
             facecolor=GREEN_DARK, edgecolor='none', zorder=0))
ax.text(0.5, 8.65, 'Haja Coração — Documentação da API (Swagger-like)',
         color='white', fontsize=13, fontweight='bold', va='center', ha='left')

# ========================================================================
# API Card
# ========================================================================
ax.add_patch(FancyBboxPatch((0.8, 1.0), 14.4, 7.3, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor='#CCCCCC', linewidth=1, zorder=1))

# API header bar
ax.add_patch(FancyBboxPatch((0.8, 7.9), 14.4, 0.4, boxstyle="round,pad=0.03",
             facecolor=GREEN_DARK, edgecolor='none', zorder=2))
ax.text(1.0, 8.1, 'POST /hmg/{bucket}  —  Upload de dados de BPM', fontsize=12, fontweight='bold',
         color='white', va='center', ha='left', zorder=3)

# Method badge
ax.add_patch(FancyBboxPatch((2.8, 7.65), 0.7, 0.25, boxstyle="round,pad=0.02",
             facecolor=BLUE, edgecolor='none', zorder=3))
ax.text(3.15, 7.77, 'PUT', fontsize=9, fontweight='bold', color='white', ha='center', va='center', zorder=4)

# Endpoint path
ax.text(3.8, 7.75, 'https://<api-id>.execute-api.us-east-1.amazonaws.com/hmg/', fontsize=9,
         color='#555', va='center', ha='left', zorder=3)
# Bucket parameter
ax.add_patch(FancyBboxPatch((5.2, 7.63), 3.4, 0.3, boxstyle="round,pad=0.02",
             facecolor='#E8F5E9', edgecolor=GREEN_MED, linewidth=1, zorder=3))
ax.text(5.3, 7.78, '{bucket}', fontsize=9, fontweight='bold', color=GREEN_DARK, va='center', ha='left', zorder=4)
ax.text(7.0, 7.75, ' Nome do bucket de destino (raw, trusted ou client)', fontsize=8, color='#666', va='center', ha='left', zorder=3)

# Description
ax.text(0.95, 7.35, 'Propósito: Receber dados brutos de BPM de todos os canais (simulador, API de ingestão, sistemas externos) e direcionar para a camada RAW do Data Lake.',
         fontsize=10, color='#444', va='center', ha='left', zorder=3, wrap=True)

# Request body section
ax.add_patch(FancyBboxPatch((0.8, 6.5), 14.4, 0.8, boxstyle="round,pad=0.03",
             facecolor='#F8FAF9', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(1.0, 7.15, 'Body (JSON)', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center', zorder=3)
# JSON code block
ax.add_patch(FancyBboxPatch((1.0, 5.7), 13.8, 0.7, boxstyle="round,pad=0.03",
             facecolor='#1E293B', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(1.2, 6.15, '{"athlete": "athlete-01", "bpm": 78, "timestamp": "2026-11-24T12:00:00Z", "sensor_id": "ws-001", "metadata": {}}',
         fontsize=8.5, color='#E2E8F0', va='center', ha='left', family='monospace', zorder=3)

# Response section
ax.add_patch(FancyBboxPatch((0.8, 4.5), 14.4, 0.8, boxstyle="round,pad=0.03",
             facecolor='#F8FAF9', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(1.0, 5.15, 'Resposta (HTTP 201 Created)', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center', zorder=3)
ax.add_patch(FancyBboxPatch((1.0, 3.6), 13.8, 0.8, boxstyle="round,pad=0.03",
             facecolor='#E8F5E9', edgecolor=GREEN_LIGHT, linewidth=1, zorder=2))
ax.text(1.2, 4.15, '{"status": "ok", "bucket": "haja-coracao-raw-<hash>", "arquivo_recebido": "2026-11-24T12-00-00_athlete-01.csv", "tamanho_bytes": 2453}',
         fontsize=8.5, color='#1B5E20', va='center', ha='left', family='monospace', zorder=3)

# Path parameters section
ax.add_patch(FancyBboxPatch((0.8, 2.3), 6.0, 1.0, boxstyle="round,pad=0.03",
             facecolor='#F8F9F8', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(1.0, 2.95, 'Parâmetros de Path', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center', zorder=3)
ax.add_patch(FancyBboxPatch((1.0, 1.8), 5.5, 0.8, boxstyle="round,pad=0.02",
             facecolor=WHITE, edgecolor='#DDD', linewidth=1, zorder=3))
ax.text(1.2, 2.4, 'bucket', fontsize=9, fontweight='bold', color=GREEN_DARK, va='center', ha='left')
ax.text(1.2, 2.15, 'string — raw | trusted | client', fontsize=8, color='#666', va='center', ha='left', zorder=4)

# Query parameters
ax.add_patch(FancyBboxPatch((7.4, 2.3), 7.2, 1.0, boxstyle="round,pad=0.03",
             facecolor='#F8F9F8', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(7.6, 2.95, 'Query Parameters', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center', zorder=3)
ax.add_patch(FancyBboxPatch((7.6, 1.8), 6.8, 0.8, boxstyle="round,pad=0.02",
             facecolor=WHITE, edgecolor='#DDD', linewidth=1, zorder=3))
ax.text(7.8, 2.45, 'campos_adicionais', fontsize=9, fontweight='bold', color='#555', va='center', ha='left')
ax.text(7.8, 2.2, 'string (opcional) — campos extras a incluir no registro', fontsize=8, color='#666', va='center', ha='left', zorder=4)

# Headers
ax.add_patch(FancyBboxPatch((0.8, 0.9), 14.4, 1.2, boxstyle="round,pad=0.03",
             facecolor='#F8F9F8', edgecolor=GREEN_MED, linewidth=1, zorder=2))
ax.text(1.0, 1.75, 'Headers obrigatórios', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center', zorder=3)
# Headers table-like
headers = [
    ('Content-Type', 'application/json'),
    ('Authorization', 'AWS4-HMAC-SHA256'),
    ('x-api-key', '<chave-do-projeto>'),
]
y_pos = 1.45
for name, val in headers:
    ax.text(1.0, y_pos, name, fontsize=9, fontweight='bold', color=GREEN_DARK, va='center', ha='left')
    ax.text(3.2, y_pos, '→', fontsize=12, color=GREEN_MED, va='center', ha='left')
    ax.text(3.6, y_pos, val, fontsize=9, color='#444', va='center', ha='left')
    y_pos -= 0.25

ax.text(0.5, 0.2, 'Válido para: PUT  |  Status: 201 (criado) ou 400 (dado inválido)  |  Limite: 20 req/min/usuário',
         fontsize=9, color='#666', va='center', ha='left', style='italic')

plt.tight_layout()
plt.savefig(r'C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\licao_judiciario_adaptado\print_swagger_hajacoracao.png', dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
print('Saved print_swagger_hajacoracao.png')

# ============ STATUS ENDPOINT DIAGRAM ============
fig2, ax2 = plt.subplots(figsize=(16, 9), dpi=150)
ax2.set_xlim(0, 16)
ax2.set_ylim(0, 9)
ax2.axis('off')
ax2.set_facecolor(BG_LIGHT)

# Title
ax2.add_patch(FancyBboxPatch((0.2, 8.3), 15.6, 0.7, boxstyle="round,pad=0.05",
              facecolor=GREEN_DARK, edgecolor='none', zorder=0))
ax2.text(0.5, 8.65, 'Haja Coração — Healthcheck do Pipeline (/saude)',
         color='white', fontsize=13, fontweight='bold', va='center', ha='left')

# Main card
ax2.add_patch(FancyBboxPatch((0.8, 1.0), 14.4, 7.3, boxstyle="round,pad=0.05",
              facecolor=WHITE, edgecolor='#CCCCCC', linewidth=1, zorder=1))

# Header
ax2.add_patch(FancyBboxPatch((0.8, 7.8), 14.4, 0.5, boxstyle="round,pad=0.03",
              facecolor='#2E7D32', edgecolor='none', zorder=2))
ax2.text(1.0, 8.05, 'GET /saude — Status do pipeline Haja Coração', fontsize=12, fontweight='bold',
         color='white', va='center', ha='left', zorder=3)

# Card grid
# Row 1: Status bar
status_color = '#2E7D32'
ax2.add_patch(FancyBboxPatch((1.0, 6.9), 14.0, 0.6, boxstyle="round,pad=0.03",
              facecolor=status_color, edgecolor='none', zorder=2))
ax2.text(1.2, 7.2, 'STATUS: OPERACIONAL', fontsize=13, fontweight='bold', color='white', va='center', ha='left', zorder=3)
ax2.text(15.0, 7.2, 'pipeline v1.4 — healthy', fontsize=10, color='white', va='center', ha='right', zorder=3)

# Row 2: Key metrics grid (3x2)
metrics = [
    ('Buckets S3', '3 (Raw, Trusted, Client)', '#2E7D32'),
    ('Lambdas ativas', '2 (Raw→Trusted, Trusted→Client)', '#2E7D32'),
    ('EC2 ativos', '3 (Jupyter, Grafana, Kali)', '#2E7D32'),
    ('n8n', 'rodando na EC2 principal', '#2E7D32'),
    ('API Gateway', 'PUT /hmg/{bucket}', '#2E7D32'),
    ('API Limite', '20 req/min/usuário', '#2E7D32'),
]
gx, gy = 1.0, 5.6
for i, (label, value, color) in enumerate(metrics):
    row = i // 3
    col = i % 3
    x = gx + col * 4.8
    y = gy - row * 1.0
    
    # Card
    ax2.add_patch(FancyBboxPatch((x, y), 4.4, 0.75, boxstyle="round,pad=0.03",
                 facecolor='#F8FAF9', edgecolor=GREEN_MED, linewidth=1, zorder=2))
    # Dot
    ax2.add_patch(plt.Circle((x + 0.25, y + 0.375), 0.1, facecolor=color, edgecolor='none', zorder=3))
    ax2.text(x + 0.55, y + 0.375, label, fontsize=10, fontweight='bold', color=GREEN_DARK, va='center', ha='left', zorder=3)
    ax2.text(x + 2.2, y + 0.375, value, fontsize=9, color='#444', va='center', ha='left', zorder=3)

# Row 3: Data pipeline diagram
ax2.add_patch(FancyBboxPatch((1.0, 2.3), 14.0, 2.0, boxstyle="round,pad=0.03",
              facecolor='#F8F9F8', edgecolor='#DDD', linewidth=1, zorder=2))
ax2.text(1.2, 4.0, 'Fluxo de Dados (RAW → TRUSTED → CLIENT)', fontsize=11, fontweight='bold',
         color=GREEN_DARK, va='center', zorder=3)

# Data buckets in pipeline
buckets = [
    ('ATLETA', 'Dados Brutos', 'bucket-coracao-raw-...', GREEN_MED),
    ('OK Dados Validados', 'Lambda Raw → Trusted', 'bucket-coracao-trusted-...', GREEN_LIGHT),
    ('APP Dados para Aplicativo', 'Lambda Trusted → Client', 'bucket-coracao-client-...', GREEN_DARK),
]
bx, by = 1.5, 2.7
for i, (name, desc, bucket, color) in enumerate(buckets):
    x = bx + i * 4.8
    # Box
    ax2.add_patch(FancyBboxPatch((x, by), 4.2, 1.3, boxstyle="round,pad=0.03",
                 facecolor=WHITE, edgecolor=color, linewidth=2, zorder=2))
    # Number badge
    ax2.add_patch(plt.Circle((x + 0.25, by + 1.1), 0.1, facecolor=color, edgecolor='none', zorder=3))
    ax2.text(x + 0.25, by + 1.1, str(i+1), fontsize=8, color='white', fontweight='bold',
             ha='center', va='center', zorder=4)
    ax2.text(x + 0.6, by + 1.1, name, fontsize=10, fontweight='bold', color=color, va='center', ha='left', zorder=3)
    ax2.text(x + 1.4, by + 0.75, desc, fontsize=8, color='#666', va='center', ha='left', zorder=3)
    ax2.text(x + 1.7, by + 0.45, bucket, fontsize=8, color='#888', va='center', ha='left', style='italic', zorder=3)
    # Arrow to next
    if i < 2:
        ax2.add_patch(FancyArrowPatch((x + 4.5, by + 0.65), (x + 4.8, by + 0.65),
                     arrowstyle='-|>', mutation_scale=18, color=GREEN_MED, linewidth=2, zorder=1))

# Row 4: Health status codes
ax2.add_patch(FancyBboxPatch((1.0, 1.1), 14.0, 1.0, boxstyle="round,pad=0.03",
              facecolor='#FFF8E1', edgecolor='#F9A825', linewidth=1, zorder=2))
ax2.text(1.2, 1.85, 'Códigos de Status Úteis', fontsize=11, fontweight='bold', color='#F57F17', va='center', zorder=3)
codes = [
    ('200', 'OK — pipeline saudável'),
    ('503', 'Serviço indeterminado — um ou mais componentes fora do ar'),
    ('429', 'Muitas requisições — limite de 20 req/min/usuário'),
    ('400', 'Requisição inválida — JSON mal formatado ou bucket desconhecido'),
]
for i, (code, desc) in enumerate(codes):
    x = 1.5 + i * 3.5
    ax2.add_patch(FancyBboxPatch((x, 1.25), 3.1, 0.45, boxstyle="round,pad=0.02",
                 facecolor=WHITE, edgecolor='#EEE', linewidth=1, zorder=3))
    ax2.text(x + 0.15, 1.47, code, fontsize=14, fontweight='bold', color=GREEN_DARK, va='center', ha='left', zorder=4)
    ax2.text(x + 1.0, 1.47, desc, fontsize=8, color='#666', va='center', ha='left', zorder=4)

plt.tight_layout()
plt.savefig(r'C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\licao_judiciario_adaptado\print_saude_hajacoracao.png', dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
print('Saved print_saude_hajacoracao.png')
