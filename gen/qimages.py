"""Render every bank question (and its mark scheme) as an exam-style image with no question number,
for the 'Build a paper' PDF maker, which stacks these with the number-masked real OCR crops and
numbers them 01, 02, ...

Geometry matches the real crops so the browser can place everything at true size:
  question images: A4 portrait page area x = 30 ... 570 pt, rendered at zoom 1.5 (like tools/past.py crops)
  mark-scheme images: A4 landscape page area x = 40 ... 817 pt, rendered at zoom 1.25
Images are cached by a hash of the question, so only changed questions are re-rendered."""
import hashlib, io, json, os
import pymupdf
from PIL import Image
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Table, Spacer

from . import pdf
from .model import Q, M

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "qimg")
MANIFEST = os.path.join(ROOT, "build", "qimg_manifest.json")
TALL = 3600


def _doc(buf, size):
    d = BaseDocTemplate(buf, pagesize=size, leftMargin=pdf.LM, rightMargin=pdf.RM, topMargin=20, bottomMargin=20)
    d.addPageTemplates([PageTemplate(id="p", frames=[Frame(pdf.LM, 20, size[0] - pdf.LM - pdf.RM, size[1] - 40, id="f",
                                                           leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)])])
    return d


def _ink_bounds(page):
    ys = []
    for b in page.get_text("dict")["blocks"]:
        ys += [b["bbox"][1], b["bbox"][3]]
    for dr in page.get_drawings():
        ys += [dr["rect"].y0, dr["rect"].y1]
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]):
            ys += [r.y0, r.y1]
    return (min(ys), max(ys)) if ys else (0, 50)


def _render(story, size, x0, x1, zoom, path):
    buf = io.BytesIO()
    d = _doc(buf, size)
    d.build(story)
    doc = pymupdf.open(stream=buf.getvalue(), filetype="pdf")
    page = doc[0]
    top, bot = _ink_bounds(page)
    pix = page.get_pixmap(clip=pymupdf.Rect(x0, max(0, top - 4), x1, bot + 6), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).quantize(colors=16)
    im.save(path, optimize=True)
    pages = len(doc)
    doc.close()
    return im.size, pages


def question_png(q, path):
    avail = A4[0] - pdf.LM - pdf.RM
    story = pdf.mcq_flow("", q, avail) if isinstance(q, M) else pdf.question_flow("", q, avail, star=False)
    return _render(story, (A4[0], TALL), 30, A4[0] - 25, 1.5, path)


def ms_png(q, path):
    W = landscape(A4)[0] - pdf.LM - pdf.RM
    widths = [2.4 * pdf.cm, W * 0.47, 1.4 * pdf.cm, W - 2.4 * pdf.cm - W * 0.47 - 1.4 * pdf.cm]
    P = pdf.para
    rows = [[P("<b>Question</b>", "msb"), P("<b>Answer</b>", "msb"), P("<b>Marks</b>", "msb"), P("<b>Guidance</b>", "msb")]]
    rows += pdf.ms_rows("", q, widths[1:4:2])
    rows.append([P("", "msc"), P("<b>Total</b>", "msb"), P(f"<b>{q.marks}</b>", "msb"), P("", "msc")])
    tb = Table(rows, colWidths=widths)
    tb.setStyle(pdf._ms_style())
    return _render([tb], (landscape(A4)[0], TALL), 40, landscape(A4)[0] - 25, 1.25, path)


def build_all(qs, ms):
    os.makedirs(OUT, exist_ok=True)
    try:
        man = json.load(open(MANIFEST))
    except Exception:
        man = {}
    done = 0
    for x in list(qs) + list(ms):
        h = hashlib.md5(repr(x).encode()).hexdigest()
        qp = os.path.join(OUT, f"{x.id}.png")
        mp = os.path.join(OUT, f"{x.id}-ms.png")
        if man.get(x.id) == h and os.path.exists(qp) and (isinstance(x, M) or os.path.exists(mp)):
            continue
        size, pages = question_png(x, qp)
        if pages > 1:
            print(f"  ! {x.id}: question taller than the render page")
        if isinstance(x, Q):
            ms_png(x, mp)
        man[x.id] = h
        done += 1
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    json.dump(man, open(MANIFEST, "w"))
    return done
