import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np

# Haja Coração color palette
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

fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')
ax.set_facecolor(BG_LIGHT)

# ---- Title bar ----
ax.add_patch(FancyBboxPatch((0.2, 8.3), 15.6, 0.7, boxstyle="round,pad=0.05",
             facecolor=GREEN_DARK, edgecolor='none', zorder=0))
ax.text(0.5, 8.65, 'Haja Coração — Fluxo de monitoramento cardiovascular em atletas de futebol',
         color='white', fontsize=13, fontweight='bold', va='center', ha='left')

# ---- Top row: Data sources ----
# Athlete sensors panel
ax.add_patch(FancyBboxPatch((0.4, 6.3), 4.6, 1.5, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_MED, linewidth=2, zorder=2))
ax.text(0.6, 7.55, 'Sensores & Wearables', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(2.4, 7.3, 'BPM, SpO2, cadence', fontsize=9, color='#555', va='center', ha='center')
# body icon
ax.add_patch(plt.Circle((0.9, 6.65), 0.25, facecolor=GREEN_DARK, edgecolor='none', zorder=3))
ax.text(0.9, 6.5, '❤️', color='white', fontsize=10, fontweight='bold', ha='center', va='center', zorder=4)

# Kali security panel
ax.add_patch(FancyBboxPatch((5.2, 6.3), 4.6, 1.5, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=RED, linewidth=2, zorder=2))
ax.text(5.4, 7.55, 'Kali Security', fontsize=11, fontweight='bold', color=RED, va='center')
ax.text(7.4, 7.3, 'Validação, pen-testing, auditoria', fontsize=9, color='#555', va='center', ha='center')
# Red shield triangle
ax.add_patch(plt.Polygon([[6.0, 6.55],[7.0, 6.55],[6.5, 6.3]], facecolor=RED, edgecolor='none', zorder=3))
ax.text(6.5, 6.2, 'ALERTA', fontsize=8, color='white', fontweight='bold', ha='center', va='center', zorder=4)

# n8n automation
ax.add_patch(FancyBboxPatch((10.0, 6.3), 4.6, 1.5, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=BLUE, linewidth=2, zorder=2))
ax.text(10.2, 7.55, 'n8n + API Gateway', fontsize=11, fontweight='bold', color=BLUE, va='center')
ax.text(12.2, 7.3, 'Automação, upload, roteamento', fontsize=9, color='#555', va='center', ha='center')
# Small gear
ax.add_patch(plt.Polygon([[12.3, 6.55],[12.3, 6.25],[12.6, 6.4]], facecolor=BLUE, edgecolor='none', zorder=3))
ax.text(12.3, 6.15, 'AUTO', fontsize=7, color='white', fontweight='bold', ha='center', va='center', zorder=4)

# ---- Middle: S3 Data Lake ----
ax.add_patch(FancyBboxPatch((2.0, 4.5), 12.0, 1.6, boxstyle="round,pad=0.05",
             facecolor='#E8F5E9', edgecolor=GREEN_DARK, linewidth=2.5, zorder=2))
ax.text(2.2, 5.9, 'S3 Data Lake — Camadas de confiança', fontsize=13, fontweight='bold', color=GREEN_DARK, va='center')
# Raw bucket
ax.add_patch(FancyBboxPatch((2.4, 4.85), 3.6, 0.9, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_MED, linewidth=1.5, zorder=3))
ax.text(2.55, 5.65, 'DATA RAW', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(3.3, 5.45, 'Dados brutos\nde sensores', fontsize=8, color='#444', va='center', ha='center')
# Trusted bucket
ax.add_patch(FancyBboxPatch((6.2, 4.85), 3.6, 0.9, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_LIGHT, linewidth=1.5, zorder=3))
ax.text(6.35, 5.65, 'DATA TRUSTED', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(7.2, 5.45, 'Dados validados\ne processados', fontsize=8, color='#444', va='center', ha='center')
# Client bucket
ax.add_patch(FancyBboxPatch((10.0, 4.85), 3.6, 0.9, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_LIGHT, linewidth=1.5, zorder=3))
ax.text(10.15, 5.65, 'DATA CLIENT', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(11.1, 5.45, 'Dados finais\npara o app', fontsize=8, color='#444', va='center', ha='center')

# ---- Bottom row: Lambda / processing ----
ax.add_patch(FancyBboxPatch((0.6, 2.8), 4.6, 1.4, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_MED, linewidth=2, zorder=2))
ax.text(0.8, 3.95, 'Lambda Raw → Trusted', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(2.2, 3.75, 'Validação + patinação\nde metadados', fontsize=9, color='#444', va='center')
ax.add_patch(plt.Circle((2.6, 3.45), 0.18, facecolor=GREEN_DARK, edgecolor='none', zorder=3))
ax.text(2.6, 3.4, '1', color='white', fontsize=8, fontweight='bold', ha='center', va='center', zorder=4)

ax.add_patch(FancyBboxPatch((5.3, 2.8), 4.6, 1.4, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=GREEN_MED, linewidth=2, zorder=2))
ax.text(5.5, 3.95, 'Lambda Trusted → Client', fontsize=11, fontweight='bold', color=GREEN_DARK, va='center')
ax.text(7.2, 3.75, 'Formatação final\npara consumo', fontsize=9, color='#444', va='center')
ax.add_patch(plt.Circle((7.6, 3.45), 0.18, facecolor=GREEN_DARK, edgecolor='none', zorder=3))
ax.text(7.6, 3.4, '2', color='white', fontsize=8, fontweight='bold', ha='center', va='center', zorder=4)

# ---- Bottom row: Visualization ----
ax.add_patch(FancyBboxPatch((9.0, 2.8), 4.6, 1.4, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor=BLUE, linewidth=2, zorder=2))
ax.text(9.2, 3.95, 'Grafana Dashboard', fontsize=11, fontweight='bold', color=BLUE, va='center')
ax.text(11.2, 3.75, 'Monitoramento em\ntempo real de BPM', fontsize=9, color='#444', va='center')
# Simple bar chart icon (mini bars)
ax.add_patch(plt.Polygon([[10.0, 3.65],[10.0, 3.45],[10.3, 3.55]], facecolor=BLUE, edgecolor='none', zorder=3))
# Chart bars
ax.add_patch(plt.Rectangle((10.0, 3.45), 0.15, 0.35, facecolor=GREEN_LIGHT, edgecolor='none', zorder=3))
ax.add_patch(plt.Rectangle((10.25, 3.45), 0.15, 0.25, facecolor=GREEN_LIGHT, edgecolor='none', zorder=3))
ax.add_patch(plt.Rectangle((10.5, 3.45), 0.15, 0.45, facecolor=GREEN_LIGHT, edgecolor='none', zorder=3))

# ---- Arrows ----
# Sensors -> Lake
ax.add_patch(FancyArrowPatch((5.0, 6.3), (2.0, 5.3), arrowstyle='-|>', mutation_scale=20,
             color=GREEN_MED, linewidth=2, zorder=1))
ax.add_patch(FancyArrowPatch((9.8, 6.3), (8.0, 5.3), arrowstyle='-|>', mutation_scale=20,
             color=GREEN_MED, linewidth=2, zorder=1))

# Lambda Raw -> Trusted
ax.add_patch(FancyArrowPatch((2.8, 4.5), (6.2, 4.5), arrowstyle='-|>', mutation_scale=20,
             color=GREEN_MED, linewidth=2.5, zorder=1))
ax.text(4.5, 4.7, 'invoke', fontsize=8, color=GREEN_DARK, ha='center', fontweight='bold')

# Lambda Trusted -> Client
ax.add_patch(FancyArrowPatch((9.8, 4.5), (12.0, 4.5), arrowstyle='-|>', mutation_scale=20,
             color=GREEN_MED, linewidth=2.5, zorder=1))

# Client -> Grafana
ax.add_patch(FancyArrowPatch((11.8, 4.5), (11.8, 3.4), arrowstyle='-|>', mutation_scale=20,
             color=GREEN_MED, linewidth=2.5, zorder=1))

# n8n -> Lambda
ax.add_patch(FancyArrowPatch((12.6, 6.3), (12.0, 4.5), arrowstyle='-|>', mutation_scale=16,
             color=BLUE, linewidth=1.5, linestyle='--', zorder=1))

# Labels
ax.text(0.6, 6.15, '1. Ingestão\n(simulador + API)', fontsize=7.5, color='#555', va='center', style='italic')
ax.text(5.4, 6.15, '2. Validação\n(Kali + pen-testing)', fontsize=7.5, color='#555', va='center', style='italic')
ax.text(10.2, 6.15, '3. Automação\n(n8n + API)', fontsize=7.5, color='#555', va='center', style='italic')

# Legend
ax.add_patch(FancyBboxPatch((0.4, 0.3), 15.2, 0.8, boxstyle="round,pad=0.05",
             facecolor=WHITE, edgecolor='#CCCCCC', linewidth=1, zorder=2))
ax.text(0.6, 0.95, 'Legendas:  ', fontsize=8, color=GREEN_DARK, fontweight='bold', va='center')
ax.add_patch(plt.Circle((1.3, 0.95), 0.08, facecolor=GREEN_MED, edgecolor='none', zorder=3))
ax.text(1.5, 0.95, 'Serviço ativo', fontsize=8, color='#444', va='center')
ax.add_patch(plt.Circle((3.2, 0.95), 0.08, facecolor=BLUE, edgecolor='none', zorder=3))
ax.text(3.4, 0.95, 'Automação / API', fontsize=8, color='#444', va='center')
ax.add_patch(plt.Circle((5.1, 0.95), 0.08, facecolor='#E8F5E9', edgecolor=GREEN_DARK, linewidth=1.5, zorder=3))
ax.text(5.3, 0.95, 'Camada de dados', fontsize=8, color='#444', va='center')

plt.tight_layout()
plt.savefig(r"C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\licao_judiciario_adaptado\fluxo_funcionamento_hajacoracao.png", dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
print('Saved fluxo_funcionamento_hajacoracao.png')
