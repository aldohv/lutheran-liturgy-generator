import json
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH


# =====================================================
# UTILIDADES DE FORMATO
# =====================================================

def set_paragraph_spacing(paragraph, space_before=6, space_after=6):
    paragraph_format = paragraph.paragraph_format
    paragraph_format.space_before = Pt(space_before)
    paragraph_format.space_after = Pt(space_after)
    paragraph_format.line_spacing = 1.15


def set_indentation(paragraph, left=0.3):
    paragraph.paragraph_format.left_indent = Inches(left)


# =====================================================
# CARGA DE BLOQUES JSON
# =====================================================

def load_json_block(filename):
    with open(f"texts/{filename}", "r", encoding="utf-8") as f:
        return json.load(f)


# =====================================================
# TÍTULO PRINCIPAL
# =====================================================

def add_main_title(document, text):

    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(18)

    set_paragraph_spacing(p, 18, 18)


# =====================================================
# TÍTULOS DE SECCIÓN
# =====================================================

def add_section_title(document, text):

    p = document.add_paragraph(text.upper(), style="SeccionLiturgica")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    fmt = p.paragraph_format
    fmt.space_before = Pt(20)
    fmt.space_after = Pt(10)


# =====================================================
# RÚBRICAS (indicaciones litúrgicas)
# =====================================================

def add_rubric(document, text):

    p = document.add_paragraph(text, style="Rubrica")

    fmt = p.paragraph_format
    fmt.space_before = Pt(6)
    fmt.space_after = Pt(2)


# =====================================================
# DIÁLOGO LITÚRGICO
# =====================================================

def add_presidente(document, text):

    p = document.add_paragraph(style="Celebrante")

    fmt = p.paragraph_format
    fmt.left_indent = Inches(0.25)
    fmt.first_line_indent = Inches(-0.25)

    role = p.add_run("P: ")
    role.bold = True

    p.add_run(text)


def add_congregacion(document, text):

    p = document.add_paragraph(style="Congregacion")

    fmt = p.paragraph_format
    fmt.left_indent = Inches(0.25)
    fmt.first_line_indent = Inches(-0.25)

    role = p.add_run("C: ")
    role.bold = True

    p.add_run(text)


# =====================================================
# RENDERIZADOR DE BLOQUES JSON
# =====================================================

def render_block(document, filename, title=None):

    if title:
        add_section_title(document, title)

    block = load_json_block(filename)

    for line in block:

        if line["type"] == "rubric":
            add_rubric(document, line["text"])

        elif line["type"] == "presidente":
            add_presidente(document, line["text"])

        elif line["type"] == "congregacion":
            add_congregacion(document, line["text"])

        elif line["type"] == "texto":

            p = document.add_paragraph(line["text"])

            set_indentation(p, 0.2)
            set_paragraph_spacing(p, 3, 3)


# =====================================================
# LITURGIA DE LA PALABRA (AUTOMÁTICA)
# =====================================================

def add_lecturas(document, lecturas):

    # Espacio antes de la sección
    p = document.add_paragraph("")
    p.paragraph_format.space_after = Pt(6)

    add_section_title(document, "LITURGIA DE LA PALABRA")

    # Orden litúrgico fijo
    orden = [
        "antiguo_testamento",
        "epistola",
        "evangelio"
    ]

    nombres = {
        "antiguo_testamento": "Antiguo Testamento",
        "epistola": "Epístola",
        "evangelio": "Evangelio"
    }

    for tipo in orden:

        if tipo not in lecturas:
            continue

        referencia = lecturas[tipo]
        titulo = nombres[tipo]

        p = document.add_paragraph(style="Normal")

        fmt = p.paragraph_format
        fmt.left_indent = Inches(0.25)

        run = p.add_run(f"{titulo}: ")
        run.bold = True

        p.add_run(referencia)