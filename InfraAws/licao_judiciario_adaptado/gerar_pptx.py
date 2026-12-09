"""
Gerador de Apresentação para o Projeto Haja Coração.
Cria apresentacao_hajacoracao.pptx com design padronizado (verde, 16:9).
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ===== Paleta Haja Coração =====
GREEN_DARK = RGBColor(0x1B, 0x5E, 0x20)
GREEN_MED = RGBColor(0x2E, 0x7D, 0x32)
GREEN_LIGHT = RGBColor(0x66, 0xBB, 0x6A)
BG_LIGHT = RGBColor(0xF5, 0xF5, 0xF5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x21, 0x21, 0x21)
TEXT_LIGHT = RGBColor(0xFF, 0xFF, 0xFF)
LILAC = RGBColor(0xCE, 0x93, 0xD8)
RED = RGBColor(0xC6, 0x28, 0x28)
ORANGE = RGBColor(0xE6, 0x51, 0x00)
BLUE = RGBColor(0x15, 0x65, 0xC0)
GRAY = RGBColor(0x75, 0x75, 0x75)
LIGHT_GREEN_BG = RGBColor(0xE8, 0xF5, 0xE9)
GRAY_BG = RGBColor(0xF5, 0xF5, 0xF5)

# ===== Configuração da apresentação (16:9) =====
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW = prs.slide_width
SH = prs.slide_height

# ===== Helpers =====
def add_slide():
    """Cria um slide em branco."""
    return prs.slides.add_slide(prs.slide_layouts[6])  # Layout em branco

def add_bg(slide, color=BG_LIGHT):
    """Adiciona fundo ao slide."""
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    bg.shadow.inherit = False
    # Send to back
    sp = bg._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)
    return bg

def add_rect(slide, x, y, w, h, color, line_color=None, line_width=None):
    """Adiciona um retângulo."""
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    if line_color:
        shp.line.color.rgb = line_color
        shp.line.width = line_width or Pt(1)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp

def add_round_rect(slide, x, y, w, h, color, line_color=None, line_width=None):
    """Adiciona um retângulo arredondado."""
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    if line_color:
        shp.line.color.rgb = line_color
        shp.line.width = line_width or Pt(1)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp

def add_text(slide, x, y, w, h, text, font_size=18, color=TEXT_DARK, bold=False,
             align=PP_ALIGN.LEFT, font_name='Calibri', anchor=MSO_ANCHOR.TOP, line_spacing=1.1):
    """Adiciona um texto """
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name
    return tb

def add_title_bar(slide, title, subtitle=None):
    """Adiciona a barra de título padrão do slide"""
    # Top bar
    add_rect(slide, 0, 0, SW, Inches(1.1), GREEN_DARK)
    # Title text
    add_text(slide, Inches(0.6), Inches(0.15), SW - Inches(1.2), Inches(0.6),
             title, font_size=30, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if subtitle:
        add_text(slide, Inches(0.65), Inches(0.65), SW - Inches(1.3), Inches(0.4),
                 subtitle, font_size=16, color=RGBColor(0xCC, 0xDD, 0xCC), bold=False,
                 anchor=MSO_ANCHOR.MIDDLE)

def add_footer(slide, page_num, total=15):
    """Adiciona rodapé com página"""
    add_rect(slide, 0, SH - Inches(0.35), SW, Inches(0.35), GREEN_DARK)
    add_text(slide, Inches(0.4), SH - Inches(0.35), Inches(4), Inches(0.35),
             'Haja Coração  •  Monitoramento Cardiovascular em Atletas de Futebol',
             font_size=9, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, SW - Inches(1.5), SH - Inches(0.35), Inches(1.1), Inches(0.35),
             f'{page_num} / {total}', font_size=9, color=WHITE, align=PP_ALIGN.RIGHT,
             anchor=MSO_ANCHOR.MIDDLE)

def add_bullet_list(slide, x, y, w, h, items, font_size=14, color=TEXT_DARK, gap=Pt(6)):
    """Adiciona lista com marcadores verdes"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.line_spacing = 1.1
        p.space_after = gap
        # Bullet marker
        run_marker = p.add_run()
        run_marker.text = '● '
        run_marker.font.size = Pt(font_size)
        run_marker.font.color.rgb = GREEN_LIGHT
        run_marker.font.bold = True
        run_marker.font.name = 'Calibri'
        # Text
        run = p.add_run()
        run.text = item
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = 'Calibri'
    return tb

def add_card(slide, x, y, w, h, fill=WHITE, line_color=None, line_width=Pt(1.5)):
    """Adiciona um card com borda"""
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line_color:
        shp.line.color.rgb = line_color
        shp.line.width = line_width
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp

# ===== SLIDE 1 — Capa =====
slide = add_slide()
add_bg(slide, BG_LIGHT)

# Green top banner
add_rect(slide, 0, 0, SW, Inches(2.8), GREEN_DARK)

# Heart icon (drawn with circles)
heart = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), Inches(0.5), Inches(1.2), Inches(1.2))
heart.fill.solid()
heart.fill.fore_color.rgb = GREEN_LIGHT
heart.line.fill.background()
heart.shadow.inherit = False
# Simple heart shape using two circles + triangle approximation
heart2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.4), Inches(0.7), Inches(1.2), Inches(1.2))
heart2.fill.solid()
heart2.fill.fore_color.rgb = GREEN_LIGHT
heart2.line.fill.background()
heart2.shadow.inherit = False

# Soccer ball icon (drawn with circles)
ball = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.7), Inches(1.7), Inches(0.8), Inches(0.8))
ball.fill.solid()
ball.fill.fore_color.rgb = GREEN_DARK
ball.line.fill.background()
ball.shadow.inherit = False
# ECG line on ball
ecg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.7), Inches(0.8), Inches(0.8))
ecg.fill.solid()
ecg.fill.fore_color.rgb = WHITE
ecg.line.fill.background()
ecg.shadow.inherit = False

# Title main
add_text(slide, Inches(3.0), Inches(0.7), SW - Inches(5), Inches(1.2),
         'Haja Coração', font_size=48, color=WHITE, bold=True)

# Subtitle
add_text(slide, Inches(3.1), Inches(1.9), SW - Inches(6), Inches(0.8),
         'Monitoramento Cardiovascular em Jogadores de Futebol',
         font_size=24, color=RGBColor(0xBB, 0xDD, 0xBB), bold=False)

# Bottom section
add_rect(slide, 0, Inches(2.8), SW, Inches(4.7), WHITE)

# Project code and school
add_text(slide, Inches(0.6), Inches(3.1), Inches(5), Inches(0.4),
         'Projeto de Pesquisa e Inovação', font_size=14, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.6), Inches(3.45), Inches(5), Inches(0.4),
         'Código: 3CCO  •  SPTECH SCHOOL', font_size=12, color=GRAY)

# Divider
add_rect(slide, Inches(0.6), Inches(3.95), Inches(3), Inches(0.04), GREEN_LIGHT)

# Description
add_text(slide, Inches(0.6), Inches(4.2), SW - Inches(1.2), Inches(2.0),
         'Sistema de monitoramento em tempo real de batida cardíaca (BPM) de atletas de futebol\n'
         'utilizando pipeline de dados e inteligência artificial aberta (open source) em AWS.',
         font_size=15, color=TEXT_DARK, line_spacing=1.4)

# Footer on title
add_footer(slide, 1)

# ===== SLIDE 2 — Contexto =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Contexto', 'Por que monitorar a cardiovascular de atletas?')

# Left column - Context
add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(5.4), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(5.2), Inches(0.5),
         'O DESAFIO', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4.2), [
    'Jogadores de futebol passam por cargas treino/partida intensas, com variações bruscas de BPM',
    'Monitoramento cardiovascular permite prever fadiga, sobrecarga e riscos cardíacos',
    'Dados em tempo real ajudam técnicos e médicos a ajustar carga de trabalho',
    'Sensores disponíveis (pulseímetros, WHOOP, Garmin, etc.) geram séries temporais ruídos e fragmentadas',
    'Dados isolados em dispositivos → pouca visibilidade para o time de saúde',
], font_size=13, color=TEXT_DARK)

# Right column - Key numbers
add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(5.4), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.5),
         'COLETA EM DESTAQUE', font_size=16, color=GREEN_DARK, bold=True)
# KPI boxes
kpis = [
    ('3', 'Dados de BPM coletados/min', GREEN_DARK),
    ('24/7', 'Monitoramento contínuo', GREEN_MED),
    ('≥95%', 'Atenuação de peaks perigosos', GREEN_LIGHT),
    ('5 anos', 'Retenção de registros clínicos', GREEN_DARK),
]
for i, (val, label, color) in enumerate(kpis):
    row = i // 2
    col = i % 2
    x = Inches(7.1) + col * Inches(2.6)
    y = Inches(2.2) + row * Inches(1.5)
    add_rect(slide, x, y, Inches(2.4), Inches(1.2), WHITE, GREEN_LIGHT)
    add_text(slide, x + Inches(0.1), y + Inches(0.15), Inches(2.2), Inches(0.5),
             val, font_size=26, color=color, bold=True)
    add_text(slide, x + Inches(0.1), y + Inches(0.65), Inches(2.2), Inches(0.4),
             label, font_size=10, color=TEXT_DARK)

add_footer(slide, 2)

# ===== SLIDE 3 — Desafio =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'O Problema', 'Principais dificuldades no monitoramento esportivo atual')

challenges = [
    ('Dados fragmentados', 'Cada sensor gerou seu próprio processo; não há consenso de fluxo único.', '13:00-14:30'),
    ('Sem automatização', 'Upload manual, geração de planilhas, dúvidas de integridade.', '14:30-16:00'),
    ('Falta de rastreabilidade', 'Dificuldade de rastrear quem consultou o que, e quando.', '16:00-17:00'),
    ('Sensibilidade de dados', 'Dados fisiológicos são pessoais; exigem controle de acesso.', '17:00-18:00'),
    ('Visualização limitada', 'Dashboards parciais; não há visão unificada da saúde do atleta.', '18:00-19:30'),
]
for i, (title, desc, time) in enumerate(challenges):
    row = i // 2
    col = i % 2
    x = Inches(0.5) + col * Inches(6.1)
    y = Inches(1.4) + row * Inches(1.8)
    # Card
    add_card(slide, x, y, Inches(5.85), Inches(1.65), WHITE, GREEN_MED)
    # Top accent
    add_rect(slide, x, y, Inches(0.12), Inches(1.65), GREEN_DARK)
    add_text(slide, x + Inches(0.3), y + Inches(0.1), Inches(5.3), Inches(0.4),
             title, font_size=16, color=GREEN_DARK, bold=True)
    add_text(slide, x + Inches(0.3), y + Inches(0.55), Inches(5.3), Inches(0.7),
             desc, font_size=12, color=TEXT_DARK)
    add_text(slide, x + Inches(0.3), y + Inches(1.25), Inches(2), Inches(0.3),
             '⏰', font_size=12, color=GRAY)
    add_text(slide, x + Inches(0.7), y + Inches(1.24), Inches(3), Inches(0.3),
             time, font_size=11, color=ORANGE, bold=True)

add_footer(slide, 3)

# ===== SLIDE 4 — Objetivo =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Objetivo', 'Proposta de solução para o monitoramento cardiovascular')

add_card(slide, Inches(0.5), Inches(1.4), Inches(12.3), Inches(2.5), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(11.7), Inches(0.6),
         'Construir um pipeline completo de dados que ',
         font_size=18, color=TEXT_DARK)
add_text(slide, Inches(0.8), Inches(2.1), Inches(11.7), Inches(0.6),
         'transforme dados brutos de BPM em decisões de saúde e treino',
         font_size=18, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(2.6), Inches(11.7), Inches(0.8),
         '“De sensor → confiança → decisão”',
         font_size=14, color=GREEN_DARK, bold=True, align=PP_ALIGN.CENTER)

# Three pillars
pillars = [
    ('INGESTÃO', 'Recepção de dados do sensor → S3 RAW', 'API, webhook, simulador', GREEN_DARK),
    ('PROCESSAMENTO', 'Validação, normalização, género dos dados', 'Lambda Raw → Trusted', GREEN_MED),
    ('CONSUMO', 'Dashboard, relatório, alerta', 'Grafana, API, app', GREEN_LIGHT),
]
for i, (title, desc, tech, color) in enumerate(pillars):
    x = Inches(0.5) + i * Inches(4.2)
    add_card(slide, x, Inches(4.3), Inches(3.9), Inches(2.5), WHITE, color, Pt(2))
    add_rect(slide, x, y + Inches(0.1), Inches(3.9), Inches(0.12), GREEN_LIGHT)
    add_text(slide, x + Inches(0.3), Inches(4.5), Inches(3.3), Inches(0.4),
             title, font_size=16, color=color, bold=True)
    add_text(slide, x + Inches(0.3), Inches(4.9), Inches(3.3), Inches(0.7),
             desc, font_size=12, color=TEXT_DARK)
    add_text(slide, x + Inches(0.3), Inches(5.5), Inches(3.3), Inches(0.4),
             f'Tecnologias: {tech}', font_size=10, color=GRAY)

add_footer(slide, 4)

# ===== SLIDE 5 — Arquitetura =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Arquitetura Proposta', 'Infraestrutura AWS para pipeline de dados esportivos')

# Architecture diagram (simplified vertical flow)
# Data sources
add_rect(slide, Inches(1.0), Inches(1.5), Inches(3.0), Inches(1.2), BG_LIGHT, GREEN_MED)
add_text(slide, Inches(1.2), Inches(1.6), Inches(2.6), Inches(0.4),
         '✅ 4 SENSORES', font_size=11, color=GREEN_DARK, bold=True)
add_text(slide, Inches(1.2), Inches(2.0), Inches(2.6), Inches(0.5),
         'Pulseímetros, WHOOP,\nGarmin, Apple Watch', font_size=10, color=TEXT_DARK)

# n8n / API
add_rect(slide, Inches(4.5), Inches(1.5), Inches(2.0), Inches(1.2), BLUE, BLUE)
add_text(slide, Inches(4.6), Inches(1.6), Inches(1.8), Inches(0.4),
         '⚙️  n8n', font_size=11, color=WHITE, bold=True)
add_text(slide, Inches(4.6), Inches(2.0), Inches(1.8), Inches(0.5),
         'Automação\n& API', font_size=10, color=WHITE)

# API Gateway
add_rect(slide, Inches(7.0), Inches(1.5), Inches(2.0), Inches(1.2), GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(1.8), Inches(0.4),
         '📡  API GW', font_size=11, color=WHITE, bold=True)
add_text(slide, Inches(7.1), Inches(2.0), Inches(1.8), Inches(0.5),
         'Upload\n& Healthcheck', font_size=10, color=WHITE)

# S3 Data Lake
add_rect(slide, Inches(9.8), Inches(1.5), Inches(2.5), Inches(1.2), GREEN_DARK)
add_text(slide, Inches(10.0), Inches(1.6), Inches(2.1), Inches(0.4),
         'S3 DATA LAKE', font_size=11, color=WHITE, bold=True)
add_text(slide, Inches(10.0), Inches(2.0), Inches(2.1), Inches(0.5),
         'Raw / Trusted / Client', font_size=10, color=RGBColor(0xCC, 0xDD, 0xCC))

# Lambda row
add_rect(slide, Inches(1.0), Inches(3.0), Inches(3.0), Inches(1.2), WHITE, GREEN_MED)
add_text(slide, Inches(1.2), Inches(3.1), Inches(2.6), Inches(0.4),
         '🖥️  EC2 Jupyter', font_size=11, color=GREEN_DARK, bold=True)
add_text(slide, Inches(1.2), Inches(3.5), Inches(2.6), Inches(0.5),
         'Ingestão &\nprocessamento', font_size=10, color=TEXT_DARK)

add_rect(slide, Inches(4.5), Inches(3.0), Inches(2.0), Inches(1.2), WHITE, GREEN_MED)
add_text(slide, Inches(4.6), Inches(3.1), Inches(1.8), Inches(0.4),
         '⚡  Lambda 1', font_size=11, color=GREEN_DARK, bold=True)
add_text(slide, Inches(4.6), Inches(3.5), Inches(1.8), Inches(0.5),
         'Raw → Trusted', font_size=10, color=TEXT_DARK)

add_rect(slide, Inches(7.0), Inches(3.0), Inches(2.0), Inches(1.2), WHITE, GREEN_MED)
add_text(slide, Inches(7.1), Inches(3.1), Inches(1.8), Inches(0.4),
         '⚡  Lambda 2', font_size=11, color=GREEN_DARK, bold=True)
add_text(slide, Inches(7.1), Inches(3.5), Inches(1.8), Inches(0.5),
         'Trusted → Client', font_size=10, color=TEXT_DARK)

# Grafana
add_rect(slide, Inches(9.8), Inches(3.0), Inches(2.5), Inches(1.2), BLUE)
add_text(slide, Inches(10.0), Inches(3.1), Inches(2.1), Inches(0.4),
         '📈  Grafana', font_size=11, color=WHITE, bold=True)
add_text(slide, Inches(10.0), Inches(3.5), Inches(2.1), Inches(0.5),
         'Dashboard\nem tempo real', font_size=10, color=WHITE)

# Kali
add_rect(slide, Inches(1.0), Inches(4.7), Inches(3.0), Inches(1.2), RGBColor(0xFD, 0xED, 0xED), RED)
add_text(slide, Inches(1.2), Inches(4.8), Inches(2.6), Inches(0.4),
         '🛡️  EC2 Kali', font_size=11, color=RED, bold=True)
add_text(slide, Inches(1.2), Inches(5.2), Inches(2.6), Inches(0.5),
         'Segurança,\npen-test', font_size=10, color=RED)

# Green arrows between boxes (simplified with lines)
def add_arrow(x1, y1, x2, y2, color=GREEN_MED):
    arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x1, y1, Inches(0.15), Inches(0.1))
    arr.fill.solid()
    arr.fill.fore_color.rgb = color
    arr.line.fill.background()
    arr.shadow.inherit = False

# Arrows for main flow
add_arrow(Inches(4.1), Inches(2.1), Inches(4.4), Inches(2.1), GREEN_MED)
add_arrow(Inches(7.0), Inches(2.1), Inches(7.0), Inches(2.1), GREEN_MED)
add_arrow(Inches(9.8), Inches(2.1), Inches(9.8), Inches(2.1), GREEN_MED)

# Arrows for processing
add_arrow(Inches(2.5), Inches(3.6), Inches(4.5), Inches(3.6), GREEN_MED)
add_arrow(Inches(5.5), Inches(3.6), Inches(7.0), Inches(3.6), GREEN_MED)
add_arrow(Inches(8.0), Inches(3.6), Inches(9.8), Inches(3.6), GREEN_MED)
add_arrow(Inches(10.7), Inches(3.6), Inches(10.7), Inches(3.6), GREEN_MED)

# Legend
add_card(slide, Inches(1.0), Inches(6.2), Inches(11.3), Inches(0.9), WHITE, GREEN_MED)
add_text(slide, Inches(1.2), Inches(6.35), Inches(10), Inches(0.6),
         '🔵  Automação (n8n)  │  🟢  Lambda  │  🟣  S3 Data Lake  │  🟡  EC2 Jupyter  │  🔴  Segurança (Kali)  │  🔵  Visualização (Grafana)',
         font_size=10, color=TEXT_DARK)

add_footer(slide, 5)

# ===== SLIDE 6 — Segurança =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Segurança e Privacidade', 'Proteção dos dados fisiológicos dos atletas')

# Two columns
add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(5.4), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(5.2), Inches(0.5),
         'PRÁTICAS DE SEGURANÇA', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4.5), [
    'Encriptação de dados em repouso (S3 SSE) e em trânsito (TLS)',
    'Máscara de dados pessoais (PII) antes do armazenamento',
    'Controle de acesso por perfil: estagiário, técnico, médico, admin',
    'Audit logs sempre ativados (quem acessou, quando, o que viu)',
    'Chaves de criptografia geradas no AWS KMS (não hardcoded)',
    'Ambiente isolado para testes de segurança: EC2 Kali',
    'Nenhum dado real de atleta em produção durante testes',
], font_size=13, color=TEXT_DARK)

add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(5.4), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.5),
         'GOVERNO DE DADOS', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(4.5), [
    'Classificação: Básico (chave), Processado, Final (controle)',
    'Retenção: dados de treino 12 meses; registros clínicos 5 anos',
    'Rastreabilidade completa: origem → processamento → consumo',
    'Critérios de acesso: mínimo necessário (least privilege)',
    'Comitê de dados esportivos valida novas fontes',
    'Alertas automáticos de acesso indevido (cloudtrail + lambda)',
    'Relatório semanal de conformidade de segurança',
], font_size=13, color=TEXT_DARK)

add_footer(slide, 6)

# ===== SLIDE 7 — Pipeline de Ingestão =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Pipeline de Ingestão', 'Como os dados chegam ao Data Lake')

steps = [
    ('1', 'SENSORES', 'Pulseímetro envia a cada minuto, além de picos de esforço', GREEN_DARK),
    ('2', 'SIMULADOR & API', 'Script gera séries temporais e HTTP POST para API Gateway', GREEN_MED),
    ('3', 'API GATEWAY', 'Recebe o payload, valida assinatura e roteia para S3 RAW', GREEN_MED),
    ('4', 'S3 RAW', 'Dados brutos armazenados (sem processamento). Aciona o Lambda.', GREEN_DARK),
]
for i, (num, title, desc, color) in enumerate(steps):
    x = Inches(0.2) + i * Inches(3.2)
    # Step box
    add_round_rect(slide, x, Inches(1.5), Inches(2.9), Inches(3.0), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.5), Inches(2.9), Inches(0.12), color)
    # Number
    add_text(slide, x + Inches(0.15), Inches(1.8), Inches(2.6), Inches(0.6),
             num, font_size=36, color=color, bold=True, align=PP_ALIGN.CENTER)
    # Title
    add_text(slide, x + Inches(0.15), Inches(2.5), Inches(2.6), Inches(0.7),
             title, font_size=14, color=GREEN_DARK, bold=True, align=PP_ALIGN.CENTER)
    # Desc
    add_text(slide, x + Inches(0.15), Inches(3.2), Inches(2.6), Inches(1.1),
             desc, font_size=10, color=GRAY, align=PP_ALIGN.CENTER)
    # Arrow to next
    if i < 3:
        add_rect(slide, x + Inches(2.9), Inches(2.7), Inches(0.25), Inches(0.3), GREEN_LIGHT)

# Bottom note
add_card(slide, Inches(0.5), Inches(5.0), Inches(12.3), Inches(1.8), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.15), Inches(11.7), Inches(0.4),
         '⚠️  ROTEIRO DE SEGURANÇA', font_size=14, color=RED, bold=True)
add_text(slide, Inches(0.8), Inches(5.55), Inches(11.7), Inches(1.1),
         '● Tensão arterial medida antes e depois do esforço\n'
         '● Pico >180 bpm em descanso → alerta automático para médico\n'
         '● BPM abaixo de 50 ou acima de 200 em esforço → parada imediata\n'
         '● Registro de linha do tempo de cada atleta (dashboarding)',
         font_size=12, color=TEXT_DARK)

add_footer(slide, 7)

# ===== SLIDE 8 — Processamento (Lambda) =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Processamento com Lambda', 'Validação e normalização dos dados de BPM')

# Lambda 1 card
add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(3.5), WHITE, GREEN_MED)
add_rect(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(0.12), GREEN_DARK)
add_text(slide, Inches(0.8), Inches(1.65), Inches(5.2), Inches(0.5),
         'Lambda 1 — Raw → Trusted', font_size=16, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(0.5),
         'Acionada: novo arquivo no bucket RAW  (S3 trigger)', font_size=12, color=GRAY)
add_bullet_list(slide, Inches(0.8), Inches(2.8), Inches(5.2), Inches(2.0), [
    'Valida schema do CSV (colunas: athlete, bpm, timestamp)',
    'Filtra pacotes com bpm fora do intervalo físico [30-250]',
    'Corrige outliers com janela móvel (média 5-min)',
    'Adiciona metadados: origin, processed_at, version',
    'Moved para bucket TRUSTED',
], font_size=12, color=TEXT_DARK)

# Lambda 2 card
add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(3.5), WHITE, GREEN_MED)
add_rect(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(0.12), GREEN_DARK)
add_text(slide, Inches(7.1), Inches(1.65), Inches(5.2), Inches(0.5),
         'Lambda 2 — Trusted → Client', font_size=16, color=GREEN_DARK, bold=True)
add_text(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(0.5),
         'Acionada: novo arquivo no bucket TRUSTED  (S3 trigger)', font_size=12, color=GRAY)
add_bullet_list(slide, Inches(7.1), Inches(2.8), Inches(5.2), Inches(2.0), [
    'Anexa somas de verificação (checksum SHA256)',
    'Classifica a série: válida, parcialmente inválida, inválida',
    'Reúne métricas agregadas (média 24h, pico, recovery, etc)',
    'Prepara payload para consumo do app (JSON)',
    'Moved/escreve para bucket CLIENT',
], font_size=12, color=TEXT_DARK)

# Flow note at bottom
add_rect(slide, Inches(0.5), Inches(5.2), Inches(12.3), Inches(1.6), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.35), Inches(11.7), Inches(0.4),
         'FLUXO:  Raw →Lambda 1→ Trusted →Lambda 2→ Client → Grafana',
         font_size=16, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(5.85), Inches(11.7), Inches(0.8),
         'Cada etapa é idempotente e regressiva: novos uploads sobrescrevem dados inconsistentes anteriormente.',
         font_size=12, color=TEXT_DARK)

add_footer(slide, 8)

# ===== SLIDE 9 — Automatização n8n =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Automação com n8n', 'Orquestração de workflows no n8n (EC2 35.153.203.100)')

# n8n card
add_round_rect(slide, Inches(0.5), Inches(1.5), Inches(4.0), Inches(4.2), BLUE, BLUE)
add_text(slide, Inches(0.8), Inches(1.7), Inches(3.4), Inches(0.5),
         '⚙️  n8n', font_size=28, color=WHITE, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.6), Inches(3.4), Inches(3.0), [
    'Workflow de ingestão HTTP',
    'Condição: bpm > 180 → alerta',
    'Condição: dados OK → S3 RAW',
    'Trigger de lambda via HTTP',
], font_size=12, color=WHITE)

# Pipeline card
add_round_rect(slide, Inches(4.8), Inches(1.5), Inches(4.0), Inches(4.2), GREEN_DARK, GREEN_MED)
add_text(slide, Inches(5.1), Inches(1.7), Inches(3.4), Inches(0.5),
         'PIPELINE', font_size=16, color=GREEN_LIGHT, bold=True)
# Steps in pipeline
pipeline_steps = [
    ('trigger', 'HTTP Webhook'),
    ('validate', 'JSON Schema'),
    ('branch', 'BPM > 180?'),
    ('yes →', 'alerta → slack → s3'),
    ('no →', 's3 raw → lambda'),
]
for i, (key, val) in enumerate(pipeline_steps):
    y = Inches(2.3) + i * Inches(0.55)
    is_yes = 'yes' in key
    is_no = 'no' in key
    if is_yes:
        c = RED
    elif is_no:
        c = GREEN_DARK
    else:
        c = WHITE
    add_text(slide, Inches(5.1), y, Inches(1.5), Inches(0.4),
             key, font_size=10, color=c, bold=True, align=PP_ALIGN.LEFT)
    add_text(slide, Inches(6.6), y, Inches(2.0), Inches(0.4),
             val, font_size=10, color=WHITE, align=PP_ALIGN.LEFT)

# Output card
add_round_rect(slide, Inches(9.1), Inches(1.5), Inches(3.8), Inches(4.2), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(9.4), Inches(1.7), Inches(3.2), Inches(0.5),
         'SAÍDA', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(9.4), Inches(2.3), Inches(3.2), Inches(3.0), [
    'Dados no S3 RAW',
    'Lambda acionada',
    'Relatório gerado',
    'Dashboard atualizado',
], font_size=12, color=TEXT_DARK)

# URL
add_text(slide, Inches(0.5), Inches(5.9), Inches(12.3), Inches(0.5),
         '🔗  http://35.153.203.100:5678  (n8n UI)',
         font_size=13, color=BLUE, bold=True)

add_footer(slide, 9)

# ===== SLIDE 10 — Qualidade de Dados =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Qualidade dos Dados', 'Métricas que garantem confiabilidade das séries de BPM')

# 4 metric cards
metrics = [
    ('Completude', '≥98%', 'Dados faltantes por período', GREEN_DARK),
    ('Validade', '≥99%', 'Série dentro dos limites fisiológicos', GREEN_MED),
    ('Consistência', '≤2% drift', 'Variância entre sensores', GREEN_LIGHT),
    ('Atenuação', '≥95%', 'Picos perigosos corrigidos', ORANGE),
]
for i, (name, value, desc, color) in enumerate(metrics):
    x = Inches(0.5) + (i % 2) * Inches(6.2)
    y = Inches(1.5) + (i // 2) * Inches(2.6)
    add_card(slide, x, y, Inches(5.85), Inches(2.3), WHITE, GREEN_MED)
    add_rect(slide, x, y, Inches(0.12), Inches(2.3), color)
    add_text(slide, x + Inches(0.4), y + Inches(0.2), Inches(5), Inches(0.4),
             name, font_size=16, color=TEXT_DARK, bold=True)
    add_text(slide, x + Inches(0.4), y + Inches(0.7), Inches(5), Inches(0.7),
             value, font_size=36, color=color, bold=True)
    add_text(slide, x + Inches(0.4), y + Inches(1.5), Inches(5), Inches(0.5),
             desc, font_size=12, color=GRAY)

# Bottom section - data states
add_text(slide, Inches(0.5), Inches(6.5), Inches(12), Inches(0.4),
         'ESTADOS DE DADOS:  ✅  Válido  │  ⚠️  Parcialmente inválido  │  ❌  Bloqueado',
         font_size=12, color=GRAY)

add_footer(slide, 10)

# ===== SLIDE 11 — API & Endpoints =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'API & Endpoints', 'Documentação resumida dos serviços expostos')

# API Gateway card
add_card(slide, Inches(0.5), Inches(1.4), Inches(6.0), Inches(4.4), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(5.4), Inches(0.5),
         '📡  API Gateway', font_size=18, color=GREEN_DARK, bold=True)
# Endpoint table
endpoints = [
    ('PUT /{bucket}', 'Upload de dados de BPM → bucket RAW', GREEN_DARK),
    ('GET /saude', 'Healthcheck do pipeline; status dos serviços', GREEN_MED),
    ('GET /relatorio', 'Relatório semanal de anomalias e impressão', GREEN_LIGHT),
]
for i, (method, desc, color) in enumerate(endpoints):
    y = Inches(2.3) + i * Inches(0.85)
    add_rect(slide, Inches(0.8), y, Inches(1.5), Inches(0.5), color)
    add_text(slide, Inches(0.8), y + Inches(0.1), Inches(1.5), Inches(0.4),
             method, font_size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(2.5), y + Inches(0.05), Inches(3.8), Inches(0.6),
             desc, font_size=11, color=TEXT_DARK)

# Lambda card
add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(2.0), WHITE, GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.5),
         '⚡  Lambdas', font_size=18, color=GREEN_DARK, bold=True)
add_text(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(1.0),
         '• lambda-raw-to-trusted-haja-coracao\n'
         '• lambda-trusted-to-client-haja-coracao\n'
         'Ambos publicados no AWS Lambda. Acionados por S3 trigger.',
         font_size=12, color=TEXT_DARK)

# Security card
add_card(slide, Inches(6.8), Inches(3.7), Inches(5.8), Inches(2.1), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(7.1), Inches(3.9), Inches(5.2), Inches(0.5),
         '🔐  Segurança da API', font_size=18, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(7.1), Inches(4.5), Inches(5.2), Inches(1.2), [
    'Autenticação via AWS SigV4 / API Keys',
    'Limite de 20 req/min/usuário',
    'Todas as respostas em JSON, com idempotência',
], font_size=12, color=TEXT_DARK)

add_footer(slide, 11)

# ===== SLIDE 12 — Status de Implementação =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Status de Implementação', 'O que está disponível e o que depende de mais trabalho')

# Table header
add_rect(slide, Inches(0.3), Inches(1.4), Inches(7.8), Inches(0.6), GREEN_DARK)
add_text(slide, Inches(0.4), Inches(1.45), Inches(2.5), Inches(0.5),
         'Componente', font_size=12, color=WHITE, bold=True)
add_text(slide, Inches(3.0), Inches(1.45), Inches(2.2), Inches(0.5),
         'Estado', font_size=12, color=WHITE, bold=True)
add_text(slide, Inches(5.3), Inches(1.45), Inches(2.5), Inches(0.5),
         'Comprovação', font_size=12, color=WHITE, bold=True)

# Table rows
rows = [
    ('EC2 Jupyter (Data Integration)', '✅ Implementado', 'Conectado, acessível via HTTP'),
    ('EC2 Grafana (Visualização)', '✅ Implementado', 'Dashboard com dados do client'),
    ('EC2 Kali (Segurança)', '✅ Implementado', 'Ambiente isolado, acessível via HTTPS'),
    ('S3 Data Lake (3 buckets)', '✅ Implementado', 'Raw, Trusted, Client criados'),
    ('Lambda Raw → Trusted', '✅ Implementado', 'Valida e move dados'),
    ('Lambda Trusted → Client', '✅ Implementado', 'Prepara payload para app'),
    ('API Gateway (PUT /hmg)', '✅ Implementado', 'Upload direto para S3'),
    ('n8n (automação)', '✅ Implementado', 'http://35.153.203.100:5678'),
    ('Grafana (dashboard)', '✅ Implementado', 'Visualização em tempo real'),
    ('Record da série de BPM', '⚠️ Pendente', 'Processamento real de séries temporais'),
    ('Dashboard oficial', '⏳ Pendente', 'Será gerado com os dados produtivos'),
    ('Relatório semanal', '⏳ Pendente', 'Automação do envio por e-mail'),
    ('Analytics (PySpark)', '🔴 Pendente', 'Pipeline de análise estatística'),
    ('Recuperação de dados', '🔴 Pendente', 'Restauração de séries corruptas'),
]
for i, (component, status, proof) in enumerate(rows):
    y = Inches(2.0) + i * Inches(0.37)
    # Row background
    if i % 2 == 0:
        add_rect(slide, Inches(0.3), y, Inches(7.7), Inches(0.37), RGBColor(0xF5, 0xF5, 0xF5))
    # Status color
    if '✅' in status:
        sc = GREEN_DARK
    elif '⚠️' in status:
        sc = ORANGE
    elif '⏳' in status:
        sc = LILAC
    else:
        sc = RED
    add_text(slide, Inches(0.4), y + Inches(0.02), Inches(2.6), Inches(0.35),
             component, font_size=10, color=TEXT_DARK)
    add_text(slide, Inches(3.1), y + Inches(0.02), Inches(2.1), Inches(0.35),
             status, font_size=10, color=sc, bold=True)
    add_text(slide, Inches(5.4), y + Inches(0.02), Inches(2.2), Inches(0.35),
             proof, font_size=9, color=GRAY)

add_footer(slide, 12, total=15)

# ===== SLIDE 13 — Comprovações =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Comprovações Executadas', 'Evidências do pipeline Haja Coração')

# Grid of evidence cards
evidences = [
    ('📄', 'PDF de responsáveis\n(17 perguntas-com-fundo)', 'Dossie compatilhado'),
    ('📊', 'Tabelas de dados\n(14 atletas, 12 linhas)', 'CSV lido com Pandas'),
    ('🔌', 'API importada\n(21 chamadas, 20 OK)', 'Status /saude ativo'),
    ('❤️', 'Resposta do healthcheck\n(operacional)', 'EC2: 35.153.203.100'),
    ('⚡', 'Lambda importadas\n(Raw→Trusted, Trusted→Client)', 'AWS Lambda'),
    ('🧩', 'n8n importado\n(workflow JSON)', 'EC2 com Docker'),
    ('📈', 'Fluxo de dados\n(Raw→Trusted→Client)', 'Esboço do pipeline'),
    ('🏗️', 'Arquitetura AWS\n(EC2 + S3 + Lambda)', 'Repositório do projeto'),
]
for i, (icon, title, desc) in enumerate(evidences):
    x = Inches(0.3) + (i % 2) * Inches(6.4)
    y = Inches(1.4) + (i // 2) * Inches(1.8)
    add_card(slide, x, y, Inches(6.1), Inches(1.6), WHITE, GREEN_MED)
    add_text(slide, x + Inches(0.2), y + Inches(0.15), Inches(0.8), Inches(0.8),
             icon, font_size=30, color=GREEN_DARK, bold=True)
    add_text(slide, x + Inches(1.1), y + Inches(0.15), Inches(4.8), Inches(0.5),
             title, font_size=13, color=GREEN_DARK, bold=True)
    add_text(slide, x + Inches(1.1), y + Inches(0.65), Inches(4.8), Inches(0.8),
             desc, font_size=11, color=GRAY)

add_footer(slide, 13)

# ===== SLIDE 14 — Próximos Passos =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Próximos Passos', 'Roadmap para conclusão do pipeline')

# 3 phases
phases = [
    ('FÁZ 1 — CORTO (1-2 semanas)', GREEN_MED, [
        'Processar séries temporais de BPM com Pandas/PySpark',
        'Gerar métricas de qualidade automaticamente',
        'Ativar logs de auditoria completos (cloudtrail)',
    ]),
    ('FÁZ 2 — MÉDIO (1 mês)', GREEN_LIGHT, [
        'Dashboard oficial no Grafana (vistoria de atletas)',
        'Relatório semanal automático de saúde cardiovascular',
        'Alertas por Slack/Webhook para picos críticos',
    ]),
    ('FÁZ 3 — LONGO (3 meses)', BLUE, [
        'Análise preditiva de riscos cardíacos (machine learning)',
        'Integração com EHR (prontuário eletrônico)',
        'Portal de acesso para médicos e técnicos',
    ]),
]
for i, (title, color, items) in enumerate(phases):
    x = Inches(0.5) + i * Inches(4.2)
    add_card(slide, x, Inches(1.5), Inches(3.9), Inches(5.2), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.5), Inches(3.9), Inches(0.12), color)
    add_text(slide, x + Inches(0.3), Inches(1.7), Inches(3.3), Inches(0.5),
             title, font_size=14, color=color, bold=True)
    add_bullet_list(slide, x + Inches(0.3), Inches(2.3), Inches(3.3), Inches(4.2), items, font_size=12, color=TEXT_DARK)

add_footer(slide, 14)

# ===== SLIDE 15 — Fechamento =====
slide = add_slide()
add_bg(slide, GREEN_DARK)

# Heart icon
heart = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(5.2), Inches(1.5), Inches(2.8), Inches(2.8))
heart.fill.solid()
heart.fill.fore_color.rgb = GREEN_LIGHT
heart.line.fill.background()
heart.shadow.inherit = False

# ECG line on heart (simple line)
heart_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.0), Inches(1.5), Inches(1.0), Inches(0.4))
heart_line.fill.solid()
heart_line.fill.fore_color.rgb = WHITE
heart_line.line.fill.background()
heart_line.shadow.inherit = False

# Thank you
add_text(slide, Inches(1.0), Inches(3.8), Inches(11.3), Inches(0.8),
         'Obrigado!', font_size=52, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
add_text(slide, Inches(1.0), Inches(4.6), Inches(11.3), Inches(0.5),
         'Haja Coração — Monitoramento Cardiovascular em Atletas de Futebol',
         font_size=18, color=RGBColor(0xBB, 0xDD, 0xBB), align=PP_ALIGN.CENTER)

# Contact info
add_text(slide, Inches(1.0), Inches(5.5), Inches(11.3), Inches(1.0),
         'EC2 n8n:  35.153.203.100:5678\n'
         'Grafana:    http://<ip-grafana>:3000\n'
         'GitHub:     github.com/hajacoracao-infra\n'
         'Projeto:      3CCO  •  SPTECH SCHOOL',
         font_size=13, color=WHITE, align=PP_ALIGN.CENTER)

add_footer(slide, 15, total=15)

# ===== SAVE =====
output_path = r'C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\licao_judiciario_adaptado\apresentacao_hajacoracao.pptx'
prs.save(output_path)
print(f'Presentation saved to: {output_path}')
print(f'Total slides: {len(prs.slides)}')
