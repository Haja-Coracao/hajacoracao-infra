"""
GERADOR DE APRESENTAÇÃO — Copilot Jurídico com DESIGN Haja Coração
Aplica o design padrão (verde, 16:9) ao conteúdo original do licao_judiciario.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ===== Paleta Haja Coração (aplicada ao conteúdo legal) =====
GREEN_DARK = RGBColor(0x1B, 0x5E, 0x20)
GREEN_MED = RGBColor(0x2E, 0x7D, 0x32)
GREEN_LIGHT = RGBColor(0x66, 0xBB, 0x6A)
BG_LIGHT = RGBColor(0xF5, 0xF5, 0xF5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x21, 0x21, 0x21)
TEXT_LIGHT = RGBColor(0xFF, 0xFF, 0xFF)
LILAC = RGBColor(0xCE, 0x93, 0xD8)
RED = RGBColor(0xC6, 0x28, 0x28)
BLUE = RGBColor(0x15, 0x65, 0xC0)
GRAY = RGBColor(0x75, 0x75, 0x75)
LIGHT_GREEN_BG = RGBColor(0xE8, 0xF5, 0xE9)
GRAY_BG = RGBColor(0xF5, 0xF5, 0xF5)

# ===== Configuração 16:9 =====
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW = prs.slide_width
SH = prs.slide_height

# ===== HELPERS =====
def add_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])

def add_bg(slide, color=BG_LIGHT):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    bg.shadow.inherit = False
    sp = bg._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)
    return bg

def add_rect(slide, x, y, w, h, color, line_color=None, line_width=None):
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
    add_rect(slide, 0, 0, SW, Inches(1.1), GREEN_DARK)
    add_text(slide, Inches(0.6), Inches(0.15), SW - Inches(1.2), Inches(0.6),
             title, font_size=30, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if subtitle:
        add_text(slide, Inches(0.65), Inches(0.65), SW - Inches(1.3), Inches(0.4),
                 subtitle, font_size=16, color=RGBColor(0xCC, 0xDD, 0xCC), anchor=MSO_ANCHOR.MIDDLE)

def add_footer(slide, page_num, total=14):
    add_rect(slide, 0, SH - Inches(0.35), SW, Inches(0.35), GREEN_DARK)
    add_text(slide, Inches(0.4), SH - Inches(0.35), Inches(4), Inches(0.35),
             'Copilot Jurídico — Demonstrando com design Haja Coração',
             font_size=9, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, SW - Inches(1.5), SH - Inches(0.35), Inches(1.1), Inches(0.35),
             f'{page_num} / {total}', font_size=9, color=WHITE, align=PP_ALIGN.RIGHT,
             anchor=MSO_ANCHOR.MIDDLE)

def add_bullet_list(slide, x, y, w, h, items, font_size=14, color=TEXT_DARK, gap=Pt(6)):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.1
        p.space_after = gap
        run_marker = p.add_run()
        run_marker.text = '● '
        run_marker.font.size = Pt(font_size)
        run_marker.font.color.rgb = GREEN_LIGHT
        run_marker.font.bold = True
        run_marker.font.name = 'Calibri'
        run = p.add_run()
        run.text = item
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = 'Calibri'
    return tb

def add_card(slide, x, y, w, h, fill=WHITE, line_color=None, line_width=Pt(1.5)):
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

def add_table(slide, x, y, w, h, headers, rows, col_widths=None):
    """Adiciona uma tabela simples com cabeçalho verde"""
    n_rows = len(rows) + 1
    n_cols = len(headers)
    rows_height = h / n_rows
    header_height = rows_height * 0.4
    # Header
    add_rect(slide, x, y, w, header_height, GREEN_DARK)
    for j, header in enumerate(headers):
        add_text(slide, x + (w * j / n_cols) + Inches(0.05), y + Inches(0.02),
                 w / n_cols - Inches(0.1), header_height - Inches(0.04),
                 header, font_size=11, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    # Rows
    for i, row in enumerate(rows):
        y_row = y + header_height + i * rows_height
        bg = WHITE if i % 2 == 0 else RGBColor(0xF8, 0xF8, 0xF8)
        add_rect(slide, x, y_row, w, rows_height, bg)
        for j, cell in enumerate(row):
            add_text(slide, x + (w * j / n_cols) + Inches(0.05), y_row + Inches(0.02),
                     w / n_cols - Inches(0.1), rows_height - Inches(0.04),
                     str(cell), font_size=9, color=TEXT_DARK, anchor=MSO_ANCHOR.MIDDLE)
    return (n_rows, n_cols)

# ===== SLIDE 1 — Capa =====
slide = add_slide()
add_bg(slide, BG_LIGHT)
add_rect(slide, 0, 0, SW, Inches(2.8), GREEN_DARK)
# Heart icon
heart = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), Inches(0.5), Inches(1.2), Inches(1.2))
heart.fill.solid()
heart.fill.fore_color.rgb = GREEN_LIGHT
heart.line.fill.background()
heart.shadow.inherit = False
# Soccer ball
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

add_text(slide, Inches(3.0), Inches(0.7), SW - Inches(5), Inches(1.2),
         'Copilot Jurídico com IA Open Source', font_size=44, color=WHITE, bold=True)
add_text(slide, Inches(3.1), Inches(1.9), SW - Inches(6), Inches(0.8),
         'Arquitetura RAG • confiabilidade • API • governança',
         font_size=22, color=RGBColor(0xBB, 0xDD, 0xBB), bold=False)
add_rect(slide, 0, Inches(2.8), SW, Inches(4.7), WHITE)
add_text(slide, Inches(0.6), Inches(3.1), Inches(5), Inches(0.4),
         'Demonstração técnica para o setor Jurídico', font_size=14, color=GREEN_DARK, bold=True)
add_rect(slide, Inches(0.6), Inches(3.55), Inches(3), Inches(0.04), GREEN_LIGHT)
add_text(slide, Inches(0.6), Inches(3.8), SW - Inches(1.2), Inches(2.0),
         'Apoiar advogados em pesquisa, classificação documental e elaboração de peças\n'
         'Reduzir tempo operacional sem substituir revisão humana\n'
         'Garantir rastreabilidade por documento, usuário, perfil e modelo\n'
         'Executar com modelos open source e custo zero por token',
         font_size=15, color=TEXT_DARK, line_spacing=1.4)
add_footer(slide, 1)

# ===== SLIDE 2 — Desafio de negócio =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Desafio de negócio', 'Reduzir tempo operacional sem substituir revisão humana')

add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(5.4), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(5.2), Inches(0.5),
         'O DESAFIO', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4.2), [
    'Advogados gastam horas procurando jurisprudência e cláusulas relevantes',
    'Classificação documental manual é lenta e sujeita a inconsistências',
    'Elaboração de peças precisa de referências constantes e verificáveis',
    'Pontos de informação muitas vezes não têm rastreabilidade por documento, usuário, perfil e modelo',
    'Custos de tokens podem subir sem controle em ambientes com LLMs',
], font_size=13, color=TEXT_DARK)

add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(5.4), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.5),
         'O QUE AGORA?', font_size=16, color=GREEN_DARK, bold=True)
kpis = [
    ('Open Source', 'LLMs sem custo por token de produção'),
    ('Rastreabilidade', 'Todo documento, usuário e perfil registrados'),
    ('Revisão Humana', 'Minutas sempre sinalizadas para análise'),
    ('Privacidade', 'PII mascarado antes da indexação e consulta'),
]
for i, (val, label) in enumerate(kpis):
    row = i // 2
    col = i % 2
    x = Inches(7.1) + col * Inches(2.6)
    y = Inches(2.2) + row * Inches(1.5)
    add_rect(slide, x, y, Inches(2.4), Inches(1.2), WHITE, GREEN_LIGHT)
    add_text(slide, x + Inches(0.1), y + Inches(0.15), Inches(2.2), Inches(0.5),
             val, font_size=22, color=GREEN_DARK, bold=True)
    add_text(slide, x + Inches(0.1), y + Inches(0.65), Inches(2.2), Inches(0.4),
             label, font_size=10, color=TEXT_DARK)

add_footer(slide, 2)

# ===== SLIDE 3 — Arquitetura proposta =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Arquitetura proposta', 'PILARES: Ingestão, Retrieval, Geração, Confiabilidade')

pillars = [
    ('INGESTÃO', 'Texto/DOCX/PDF/CSV/XLSX → metadados → mascaramento PII', GREEN_DARK),
    ('RETRIVAL', 'Bi-encoder para candidatos; cross-encoder para reranking', GREEN_MED),
    ('GERAÇÃO', 'LLM open source com prompts versionados (v3)', GREEN_LIGHT),
    ('CONFIANÇA', 'Rastreabilidade por documento, usuário, perfil e modelo', RGBColor(0x0D, 0x47, 0xA1)),
]
for i, (title, desc, color) in enumerate(pillars):
    x = Inches(0.5) + i * Inches(3.2)
    add_card(slide, x, Inches(1.5), Inches(2.95), Inches(3.5), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.5), Inches(2.95), Inches(0.12), color)
    add_text(slide, x + Inches(0.2), Inches(1.75), Inches(2.5), Inches(0.4),
             title, font_size=14, color=color, bold=True)
    add_text(slide, x + Inches(0.2), Inches(2.3), Inches(2.5), Inches(2.5),
             desc, font_size=11, color=TEXT_DARK, line_spacing=1.3)

# Bottom note
add_card(slide, Inches(0.5), Inches(5.3), Inches(12.3), Inches(1.5), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.5), Inches(11.7), Inches(0.4),
         'TECNOLOGIAS', font_size=14, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.8),
         'LangChain • ChromaDB • Sentence-Transformers (bi-encoder) • Cross-encoder\n'
         'FastAPI • Swagger • RAG two-stage • Prompt versioning • Auditoria por log JSONL',
         font_size=13, color=TEXT_DARK)

add_footer(slide, 3)

# ===== SLIDE 4 — Segurança e privacidade =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Segurança e privacidade', 'Proteção de dados pessoais e sigilo por perfil')

add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(5.4), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(5.2), Inches(0.5),
         'PRÁTICAS DE SEGURANÇA', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4.5), [
    'Mascaramento de CPF, e-mail e telefone antes da indexação',
    'Controle por público, interno, confidencial e restrito',
    'Estagiário: interno | Advogado: confidencial | Admin: restrito',
    'Chaves didáticas devem ser substituídas por cofre/SSO em produção',
    'Dados pessoais e documentos fictícios neste kit',
    'Rastreabilidade por documento, usuário, perfil e modelo',
], font_size=13, color=TEXT_DARK)

add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(5.4), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.5),
         'GOVERNO DE DADOS', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(4.5), [
    'Mascaramento automático de PII antes da indexação no vector DB',
    'Níveis de acesso: interno, confidencial, restrito',
    'Audit logs de cada consulta (documento, usuário, perfil, modelo)',
    'Prompts versionados com controle de alterações',
    'Recusa explícita quando a informação não está na base',
    'Minutas sinalizadas: requerem revisão de advogado',
], font_size=13, color=TEXT_DARK)

add_footer(slide, 4)

# ===== SLIDE 5 — Pipeline de ingestão =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Pipeline de ingestão', 'Do documento bruto ao vetor indexado')

steps = [
    ('1', 'Extração de texto', 'Leitura de DOCX, PDF, CSV ou XLSX', GREEN_DARK),
    ('2', 'Front matter / classificação', 'Leitura de metadados ou classificação automática', GREEN_MED),
    ('3', 'Mascaramento PII', 'CPF, e-mail, telefone são anonimizados', GREEN_MED),
    ('4', 'Fragmentação contextual', 'Chunking por cláusula ou tamanho', GREEN_LIGHT),
    ('5', 'Vetores no ChromaDB', 'Metadados de sigilo e rastreabilidade', GREEN_DARK),
]
for i, (num, title, desc, color) in enumerate(steps):
    x = Inches(0.2) + i * Inches(2.6)
    add_round_rect(slide, x, Inches(1.5), Inches(2.4), Inches(4.0), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.5), Inches(2.4), Inches(0.12), color)
    add_text(slide, x + Inches(0.1), Inches(1.7), Inches(2.2), Inches(0.6),
             num, font_size=32, color=color, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, x + Inches(0.1), Inches(2.4), Inches(2.2), Inches(0.6),
             title, font_size=13, color=GREEN_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, x + Inches(0.1), Inches(3.1), Inches(2.2), Inches(2.0),
             desc, font_size=11, color=GRAY, align=PP_ALIGN.CENTER)
    if i < 4:
        add_rect(slide, x + Inches(2.4), Inches(2.6), Inches(0.2), Inches(0.4), GREEN_LIGHT)

add_card(slide, Inches(0.5), Inches(5.8), Inches(12.3), Inches(1.0), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.5),
         'RESULTADO: base vetorial com metadados de sigilo, pronta para busca vetorial',
         font_size=14, color=GREEN_DARK, bold=True)

add_footer(slide, 5)

# ===== SLIDE 6 — RAG em duas etapas =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'RAG em duas etapas', 'Busca vetorial + reranking para maior precisão')

# Step 1
add_card(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(3.5), WHITE, GREEN_MED)
add_rect(slide, Inches(0.5), Inches(1.4), Inches(5.8), Inches(0.12), GREEN_DARK)
add_text(slide, Inches(0.8), Inches(1.65), Inches(5.2), Inches(0.5),
         'ETAPA 1 — Busca vetorial', font_size=16, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(0.5),
         'k candidatos retornados pelo bi-encoder', font_size=12, color=GRAY)
add_bullet_list(slide, Inches(0.8), Inches(2.8), Inches(5.2), Inches(2.0), [
    'Consulta do usuário → embedding do prompt',
    'Busca nos k vetores mais próximos no ChromaDB',
    'Filtro por nível de sigilo antes da recuperação',
    'Retorno de fragmentos com metadados de origem',
], font_size=12, color=TEXT_DARK)

# Step 2
add_card(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(3.5), WHITE, GREEN_MED)
add_rect(slide, Inches(6.8), Inches(1.4), Inches(5.8), Inches(0.12), GREEN_DARK)
add_text(slide, Inches(7.1), Inches(1.65), Inches(5.2), Inches(0.5),
         'ETAPA 2 — Reranking', font_size=16, color=GREEN_DARK, bold=True)
add_text(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(0.5),
         'cross-encoder escolhe os fragmentos mais pertinentes', font_size=12, color=GRAY)
add_bullet_list(slide, Inches(7.1), Inches(2.8), Inches(5.2), Inches(2.0), [
    'Cross-encoder rerank the k candidatos por relevância',
    'Prompt v3 exige resposta apenas dos fragmentos numerados',
    'Recusa explícita quando a informação não está na base',
    'Cada resposta inclui fonte e score de confiabilidade',
], font_size=12, color=TEXT_DARK)

# Bottom
add_rect(slide, Inches(0.5), Inches(5.2), Inches(12.3), Inches(1.6), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.35), Inches(11.7), Inches(0.4),
         'RESULTADO: resposta fundamentada, com fontes citadas e escore de confiabilidade',
         font_size=14, color=GREEN_DARK, bold=True)
add_text(slide, Inches(0.8), Inches(5.8), Inches(11.7), Inches(0.8),
         'F — fundamentação das frases  │  R — qualidade da recuperação\n'
         'N — fidelidade de números e normas  │  C — validade das citações\n'
         'Score 0–100 e faixas: Alta, Média, Baixa ou Sem resposta',
         font_size=12, color=TEXT_DARK)

add_footer(slide, 6)

# ===== SLIDE 7 — Grau de confiabilidade =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Grau de confiabilidade', 'Score 0–100 com faixas de classificação')

# 4 cards for the 4 criteria
criteria = [
    ('F', 'Fundamentação', 'Verifica se cada frase da resposta está apoiada no documento fonte', GREEN_DARK),
    ('R', 'Qualidade da recuperação', 'Mede se o contexto recuperado era relevante para a pergunta', GREEN_MED),
    ('N', 'Fidelidade de números e normas', 'Verifica se números, prazos e referências estão corretos', GREEN_LIGHT),
    ('C', 'Validade das citações', 'Confirma se as citações e referências são válidas', RGBColor(0x0D, 0x47, 0xA1)),
]
for i, (code, name, desc, color) in enumerate(criteria):
    x = Inches(0.5) + i * Inches(3.2)
    add_card(slide, x, Inches(1.4), Inches(2.95), Inches(4.0), WHITE, color, Pt(2))
    # Circle with letter
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(1.0), Inches(1.7), Inches(0.9), Inches(0.9))
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.fill.background()
    circle.shadow.inherit = False
    add_text(slide, x + Inches(1.0), Inches(1.75), Inches(0.9), Inches(0.8),
             code, font_size=30, color=WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, x + Inches(0.2), Inches(2.8), Inches(2.5), Inches(0.5),
             name, font_size=14, color=GREEN_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, x + Inches(0.2), Inches(3.4), Inches(2.5), Inches(1.8),
             desc, font_size=11, color=TEXT_DARK, align=PP_ALIGN.CENTER)

# Score legend
add_card(slide, Inches(0.5), Inches(5.7), Inches(12.3), Inches(1.1), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(5.85), Inches(11.7), Inches(0.4),
         'ESCALA DE SCORES', font_size=14, color=GREEN_DARK, bold=True)
# Score bars
scores = [
    ('90–100', 'Alta', GREEN_DARK),
    ('70–89', 'Média', GREEN_LIGHT),
    ('50–69', 'Baixa', ORANGE := RGBColor(0xE6, 0x51, 0x00)),
    ('0–49', 'Sem resposta', RED),
]
for i, (range, label, color) in enumerate(scores):
    x = Inches(0.6) + i * Inches(3.0)
    add_text(slide, x, Inches(6.2), Inches(0.7), Inches(0.3),
             range, font_size=11, color=GRAY, bold=True)
    add_rect(slide, x + Inches(0.7), Inches(6.3), Inches(1.8), Inches(0.2), color)
    add_text(slide, x, Inches(6.55), Inches(2.5), Inches(0.3),
             label, font_size=11, color=TEXT_DARK, bold=True)

add_footer(slide, 7)

# ===== SLIDE 8 — Política de uso de minutas =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Política de uso de minutas', 'Minutas geradas por IA exigem revisão humana')

add_card(slide, Inches(0.5), Inches(1.4), Inches(12.3), Inches(2.0), WHITE, GREEN_MED)
add_text(slide, Inches(0.8), Inches(1.6), Inches(11.7), Inches(0.4),
         'REGRAS DE USO', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(11.7), Inches(1.2), [
    'Toda minuta informa que requer revisão de advogado',
    'Campos faltantes recebem [PREENCHER: …]',
    'Faixa Baixa retorna liberada_para_uso=false — minuta bloqueada',
    'Pendências combinam frases sem suporte e alertas visíveis',
], font_size=14, color=TEXT_DARK)

# Warning box
add_rect(slide, Inches(0.5), Inches(3.8), Inches(12.3), Inches(2.5), RGBColor(0xFF, 0xF8, 0xED), ORANGE)
add_text(slide, Inches(0.8), Inches(4.0), Inches(11.7), Inches(0.5),
         '⚠️  ATENÇÃO', font_size=16, color=ORANGE, bold=True)
add_text(slide, Inches(0.8), Inches(4.5), Inches(11.7), Inches(1.5),
         '● Minutas não substituem parecer profissional\n'
         '● Todas as minutas são assinadas "revisão recomendada"\n'
         '● Campos críticos (datas, valores, nomes) são marcados para confirmação\n'
         '● O advogado responsável aprova ou rejeita o conteúdo final',
         font_size=13, color=TEXT_DARK)

add_footer(slide, 8)

# ===== SLIDE 9 — Governança da API =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Governança da API', 'Perfis, limites e rastreabilidade das consultas')

# Profile cards
profiles = [
    ('Estagiário', 'Consultas internas', GREEN_MED),
    ('Advogado', 'Confiencial, minutas sinalizadas', GREEN_DARK),
    ('Admin', 'Restrito, acesso a log e métricas', BLUE),
]
for i, (role, desc, color) in enumerate(profiles):
    x = Inches(0.5) + i * Inches(4.2)
    add_round_rect(slide, x, Inches(1.4), Inches(3.9), Inches(2.5), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.4), Inches(3.9), Inches(0.12), color)
    add_text(slide, x + Inches(0.3), Inches(1.6), Inches(3.3), Inches(0.4),
             role, font_size=16, color=color, bold=True)
    add_text(slide, x + Inches(0.3), Inches(2.1), Inches(3.3), Inches(1.5),
             desc, font_size=13, color=TEXT_DARK)

add_card(slide, Inches(0.5), Inches(4.2), Inches(12.3), Inches(2.6), LIGHT_GREEN_BG, GREEN_MED)
add_text(slide, Inches(0.8), Inches(4.4), Inches(11.7), Inches(0.5),
         'GOVERNO TÉCNICO', font_size=16, color=GREEN_DARK, bold=True)
add_bullet_list(slide, Inches(0.8), Inches(4.9), Inches(11.7), Inches(1.8), [
    '20 consultas por minuto por usuário (limite por perfil)',
    'HTTP 429 ao exceder o limite — mensagem JSON com retry-after',
    'Log JSONL com: entrada, saída, hash, fontes e modelos',
    'Feedback e indicadores de aprovação por usuário e modelo',
    'Perfis de acesso controlados e auditados por IAM',
], font_size=13, color=TEXT_DARK)

add_footer(slide, 9)

# ===== SLIDE 10 — Fluxo de funcionamento =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Fluxo de funcionamento', 'Do documento à minuta revisada')

# Flow with 5 steps
flow_steps = [
    ('1', 'DOCUMENTO', 'Envio de texto, PDF, DOCX, CSV ou XLSX', GREEN_DARK),
    ('2', 'INDEXAÇÃO', 'Extração, metadados, mascaramento PII, vetores', GREEN_MED),
    ('3', 'CONSULTA', 'Busca vetorial + reranking + filtro de sigilo', GREEN_MED),
    ('4', 'MINUTA', 'Geração de texto com source e score de confiabilidade', GREEN_LIGHT),
    ('5', 'REVISÃO', 'Sinocal para advogado — revisão humana final', BLUE),
]
for i, (num, title, desc, color) in enumerate(flow_steps):
    x = Inches(0.2) + i * Inches(2.6)
    add_round_rect(slide, x, Inches(1.4), Inches(2.4), Inches(4.5), WHITE, color, Pt(2))
    add_rect(slide, x, Inches(1.4), Inches(2.4), Inches(0.12), color)
    add_text(slide, x + Inches(0.1), Inches(1.6), Inches(2.2), Inches(0.6),
             num, font_size=32, color=color, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, x + Inches(0.1), Inches(2.3), Inches(2.2), Inches(0.6),
             title, font_size=13, color=GREEN_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, x + Inches(0.1), Inches(2.9), Inches(2.2), Inches(2.5),
             desc, font_size=11, color=GRAY, align=PP_ALIGN.CENTER)
    if i < 4:
        add_rect(slide, x + Inches(2.4), Inches(2.6), Inches(0.2), Inches(0.4), GREEN_LIGHT)

# Final note
add_rect(slide, Inches(0.5), Inches(6.1), Inches(12.3), Inches(0.8), GREEN_DARK)
add_text(slide, Inches(0.8), Inches(6.25), Inches(11.7), Inches(0.5),
         'Pipeline completo: documento → indexação → consulta → minuta → revisão humana',
         font_size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

add_footer(slide, 10)

# ===== SLIDE 11 — Respostas comprovadas (tabela) =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Respostas comprovadas — amostra', '17 perguntas com fonte e fundamento')

# Load the CSV data
import csv
csv_path = r'C:\Users\Alexandre\Downloads\licao_judiciario\respostas_perguntas.csv'
rows = []
with open(csv_path, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)  # skip header
    for row in reader:
        rows.append(row)

# Table
table_x = Inches(0.3)
table_y = Inches(1.4)
table_w = SW - Inches(0.6)
table_h = Inches(4.6)

headers = ['Pergunta', 'Resposta comprovada', 'Fonte / Fundamento']
col_widths = [table_w * 0.45, table_w * 0.30, table_w * 0.25]

add_table(slide, table_x, table_y, table_w, table_h, headers, rows, col_widths)

# Note
add_text(slide, Inches(0.5), Inches(6.2), Inches(12), Inches(0.5),
         'Fontes: Documentos fictícios da pasta base_conhecimento (01–10). Ver dossie_comprovacoes.md para detalhes.',
         font_size=10, color=GRAY)

add_footer(slide, 11)

# ===== SLIDE 12 — Status da implementação =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Status da implementação', 'Componentes com status e comprovação')

# Table
headers = ['Componente', 'Status', 'Comprovação']
rows = [
    ('RAG e ingestão', 'Implementado', 'nucleo.py'),
    ('Privacidade PII', 'Implementado', 'mascarar_pii'),
    ('Sigilo por perfil', 'Implementado', 'PERFIS / _filtro'),
    ('Confiabilidade', 'Implementado', 'avaliar_confiabilidade'),
    ('API REST/Swagger', 'Implementado', 'api.py'),
    ('Minuta bloqueada', 'Implementado', 'liberada_para_uso'),
    ('Limite por usuário', 'Implementado', '20 chamadas/minuto'),
    ('Relatório semanal', 'Implementado', '/relatorio'),
    ('Recall/MRR real', 'Pendente de execução', 'Inicializar modelos na infraestrutura'),
    ('AUC real', 'Pendente de execução', 'Executar conjunto calibrado'),
]

table_x = Inches(0.3)
table_y = Inches(1.4)
table_w = SW - Inches(0.6)
table_h = Inches(4.5)

add_table(slide, table_x, table_y, table_w, table_h, headers, rows)

# Legend
add_text(slide, Inches(0.5), Inches(6.2), Inches(12), Inches(0.5),
         'Verde: implementado | Lilás: pendente de execução | Próximos: conjunto calibrado e métricas reais',
         font_size=10, color=GRAY)

add_footer(slide, 12)

# ===== SLIDE 13 — Comprovações executadas =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Comprovações executadas', 'Evidências do pacote original do licao_judiciario')

evidences = [
    ('📄', '17 respostas da base de avaliação organizadas com fonte e fundamento', 'CSV completo'),
    ('📊', 'Duas tabelas CSV lidas e medidas por pandas', 'Análise determinística'),
    ('🔌', 'API importada com sucesso em ambiente Python', 'Status /saude'),
    ('⚙️', '/saude responde aguardando inicialização antes de carregar o modelo', 'Healthcheck'),
    ('📈', '21 chamadas ao limitador: 20 permitidas e 1 bloqueada', 'Limite por usuário'),
    ('📋', 'Relatório semanal validado com dados controlados', 'Dashboard /relatorio'),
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

# ===== SLIDE 14 — Roteiro para a entrevista técnica =====
slide = add_slide()
add_bg(slide)
add_title_bar(slide, 'Roteiro para a entrevista técnica', 'Sequência de demonstração proposta')

steps = [
    ('1', 'Inicializar modelos open source e carregar a base', GREEN_DARK),
    ('2', 'Demonstrar upload de documento e consulta no Swagger', GREEN_MED),
    ('3', 'Exibir documento, fragmento, citações e score', GREEN_MED),
    ('4', 'Gerar minuta; revisar campos PREENCHER e pendências', GREEN_LIGHT),
    ('5', 'Mostrar log, feedback, monitoramento e relatório', BLUE),
    ('6', 'Executar comparação lado a lado com IA paga', GREEN_DARK),
    ('7', 'Apresentar limites, riscos e plano de implantação corporativa', RED),
]
for i, (num, title, color) in enumerate(steps):
    y = Inches(1.4) + i * Inches(0.7)
    add_round_rect(slide, Inches(0.5), y, Inches(12.3), Inches(0.55), WHITE, color, Pt(1))
    add_text(slide, Inches(0.7), y + Inches(0.05), Inches(0.4), Inches(0.45),
             num, font_size=16, color=color, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, Inches(1.3), y + Inches(0.05), Inches(11.2), Inches(0.45),
             title, font_size=12, color=TEXT_DARK, anchor=MSO_ANCHOR.MIDDLE)

add_footer(slide, 14)

# ===== SAVE =====
output_path = r'C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\licao_judiciario_adaptado\apresentacao_pilot_juridico_v2.pptx'
prs.save(output_path)
print(f'Saved: {output_path}')
print(f'Total slides: {len(prs.slides)}')
