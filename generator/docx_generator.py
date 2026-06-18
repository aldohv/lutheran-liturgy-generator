from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from datetime import datetime

from generator.sections import *
from data.propers import get_propers
from data.psalter import get_psalm


# =========================
# MESES EN ESPAÑOL
# =========================

MESES = {
    "January": "enero",
    "February": "febrero",
    "March": "marzo",
    "April": "abril",
    "May": "mayo",
    "June": "junio",
    "July": "julio",
    "August": "agosto",
    "September": "septiembre",
    "October": "octubre",
    "November": "noviembre",
    "December": "diciembre"
}


def fecha_espanol(fecha):

    fecha_dt = datetime.strptime(str(fecha), "%Y-%m-%d")
    texto = fecha_dt.strftime("%d de %B de %Y")

    for eng, esp in MESES.items():
        texto = texto.replace(eng, esp)

    return texto


# =========================
# CREAR ESTILOS
# =========================

def create_styles(document):

    styles = document.styles

    if "Rubrica" not in styles:
        style = styles.add_style("Rubrica", WD_STYLE_TYPE.PARAGRAPH)
        font = style.font
        font.name = "Times New Roman"
        font.size = Pt(11)
        font.italic = True
        font.color.rgb = RGBColor(160, 0, 0)

    if "Celebrante" not in styles:
        style = styles.add_style("Celebrante", WD_STYLE_TYPE.PARAGRAPH)
        font = style.font
        font.name = "Times New Roman"
        font.size = Pt(12)

    if "Congregacion" not in styles:
        style = styles.add_style("Congregacion", WD_STYLE_TYPE.PARAGRAPH)
        font = style.font
        font.name = "Times New Roman"
        font.size = Pt(12)

    if "SeccionLiturgica" not in styles:
        style = styles.add_style("SeccionLiturgica", WD_STYLE_TYPE.PARAGRAPH)
        font = style.font
        font.name = "Times New Roman"
        font.size = Pt(14)
        font.bold = True


# =========================
# GENERAR DOCUMENTO
# =========================

def generate_liturgy_doc(fecha, nombre_domingo, datos):

    document = Document()

    create_styles(document)

    propers = get_propers(nombre_domingo)

    # =========================
    # MÁRGENES
    # =========================

    section = document.sections[0]

    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    # =========================
    # FUENTE BASE
    # =========================

    style = document.styles['Normal']
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(12)

    # =========================
    # TÍTULO
    # =========================

    add_main_title(document, "SERVICIO DIVINO")
    add_main_title(document, nombre_domingo)

    fecha_texto = fecha_espanol(fecha)

    p = document.add_paragraph(fecha_texto)
    p.alignment = 1

    document.add_paragraph("")

    # =========================
    # HIMNO DE ENTRADA
    # =========================

    if "himnos" in propers:
        add_rubric(document, f"Himno de entrada: {propers['himnos']['entrada']}")
        document.add_paragraph("")

    # =========================
    # COLOR LITÚRGICO
    # =========================

    if "color" in datos:
        add_rubric(document, f"Color litúrgico: {datos['color']}")

    document.add_paragraph("")

    # =====================================================
    # CONFESIÓN Y ABSOLUCIÓN
    # =====================================================

    render_block(document, "confesion.json", "CONFESIÓN Y ABSOLUCIÓN")

    # =====================================================
    # SERVICIO DE LA PALABRA
    # =====================================================

    add_section_title(document, "SERVICIO DE LA PALABRA")

    # INTROITO CON SALMO COMPLETO

    if "introito" in propers:

        psalm_name = propers["introito"]

        add_section_title(document, "INTROITO")
        add_rubric(document, psalm_name)

        psalm_lines = get_psalm(psalm_name)

        for line in psalm_lines:
            add_congregacion(document, line)

        document.add_paragraph("")

    render_block(document, "kyrie.json")
    render_block(document, "gloria.json")

    # COLECTA

    if "colecta" in propers:

        add_section_title(document, "COLECTA DEL DÍA")

        p = document.add_paragraph(propers["colecta"])
        p.paragraph_format.space_after = Pt(12)

    # =====================================================
    # LECTURAS
    # =====================================================

    if "lecturas" in datos:
        add_lecturas(document, datos["lecturas"])

    # =====================================================
    # CREDO
    # =====================================================

    render_block(document, "credo.json", "CREDO")

    # HIMNO DEL DÍA

    if "himnos" in propers:
        add_rubric(document, f"Himno del día: {propers['himnos']['dia']}")

    # =====================================================
    # OFERTORIO
    # =====================================================

    render_block(document, "ofertorio.json")

    # =====================================================
    # SERVICIO DEL SACRAMENTO
    # =====================================================

    add_section_title(document, "SERVICIO DEL SACRAMENTO")

    render_block(document, "sanctus.json")
    render_block(document, "agnus_dei.json")
    render_block(document, "nunc_dimittis.json")

    # HIMNO DE COMUNIÓN

    if "himnos" in propers:
        add_rubric(document, f"Himno de comunión: {propers['himnos']['comunion']}")

    # =====================================================
    # PADRE NUESTRO
    # =====================================================

    render_block(document, "padre_nuestro.json")

    # =====================================================
    # BENDICIÓN
    # =====================================================

    render_block(document, "bendicion.json")

    # HIMNO FINAL

    if "himnos" in propers:
        add_rubric(document, f"Himno de salida: {propers['himnos']['salida']}")

    # =====================================================
    # GUARDAR DOCUMENTO
    # =====================================================

    filename = f"{nombre_domingo}_{fecha}.docx"

    document.save(f"output/{filename}")

    print(f"Documento generado: output/{filename}")