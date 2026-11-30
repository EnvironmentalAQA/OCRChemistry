"""Exam-style PDFs (reportlab): question papers laid out like an OCR A Level paper
(cover, Section A multiple choice with answer boxes, Section B with (a)/(i) parts, dotted
answer lines, [marks] at the right) and mark schemes in OCR's table format
(Question | Answer | Marks | Guidance)."""
import os, re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                Flowable, KeepTogether, PageBreak, CondPageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from . import chem, figures
from .model import T, S, Scheme, C, Sp, Ax, TLC, P, Q, M

FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FONT_DIR, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(FONT_DIR, "ariali.ttf")))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", os.path.join(FONT_DIR, "arialbi.ttf")))
pdfmetrics.registerFont(TTFont("Sym", os.path.join(FONT_DIR, "seguisym.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-BoldItalic")

PAGE_W, PAGE_H = A4
LM, RM, TM, BM = 1.6 * cm, 1.6 * cm, 1.7 * cm, 1.7 * cm
NUM_W = 0.95 * cm      # question-number gutter
PART_W = 0.85 * cm     # (a) gutter
SUB_W = 0.9 * cm       # (i) gutter
MARK_W = 1.0 * cm

ST = {
    "body": ParagraphStyle("body", fontName="Arial", fontSize=10.5, leading=14.5),
    "bold": ParagraphStyle("bold", fontName="Arial-Bold", fontSize=10.5, leading=14.5),
    "small": ParagraphStyle("small", fontName="Arial", fontSize=8.5, leading=11),
    "cap": ParagraphStyle("cap", fontName="Arial-Bold", fontSize=10, leading=13, alignment=TA_CENTER),
    "cell": ParagraphStyle("cell", fontName="Arial", fontSize=9.5, leading=12.5),
    "cellb": ParagraphStyle("cellb", fontName="Arial-Bold", fontSize=9.5, leading=12.5),
    "msc": ParagraphStyle("msc", fontName="Arial", fontSize=9, leading=11.8),
    "msb": ParagraphStyle("msb", fontName="Arial-Bold", fontSize=9, leading=11.8),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=20, leading=25),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=13.5, leading=18),
    "center": ParagraphStyle("center", fontName="Arial-Bold", fontSize=11, leading=15, alignment=TA_CENTER),
}


def para(s, style="body"):
    return Paragraph(chem.pdf(s), ST[style] if isinstance(style, str) else style)


# ----------------------------------------------------------------------------- answer furniture
class Lines(Flowable):
    """Dotted answer lines; the last ends with [n]."""
    def __init__(self, n, marks=None, width=None, prefix="", unit=""):
        super().__init__()
        self.n, self.marks, self.prefix, self.unit = n, marks, prefix, unit
        self.width = width

    def wrap(self, aw, ah):
        self.width = aw
        return aw, self.n * 0.82 * cm

    def split(self, aw, ah):
        k = int(ah // (0.82 * cm))
        if k <= 0 or k >= self.n:
            return []
        return [Lines(k, None, aw), Lines(self.n - k, self.marks, aw, self.prefix, self.unit)]

    def draw(self):
        c = self.canv
        c.setFont("Arial", 9)
        right = self.width - MARK_W
        for i in range(self.n):
            y = (self.n - i - 1) * 0.82 * cm + 0.18 * cm
            last = i == self.n - 1
            x0 = 0
            if last and self.prefix:
                c.setFont("Arial", 10.5)
                c.drawString(0, y + 1, chem.plain(self.prefix))
                x0 = pdfmetrics.stringWidth(chem.plain(self.prefix), "Arial", 10.5) + 4
            x1 = right - (pdfmetrics.stringWidth(chem.plain(self.unit), "Arial", 10.5) + 6 if last and self.unit else 0)
            c.setFont("Arial", 9)
            dots = "." * int((x1 - x0) / pdfmetrics.stringWidth(".", "Arial", 9))
            c.drawString(x0, y, dots)
            if last and self.unit:
                c.setFont("Arial", 10.5)
                c.drawString(x1 + 4, y + 1, chem.plain(self.unit))
            if last and self.marks is not None:
                c.setFont("Arial-Bold", 10.5)
                c.drawRightString(self.width, y + 1, f"[{self.marks}]")


class Box(Flowable):
    """Blank space (drawing / working), optionally framed, with [n] at the bottom right."""
    def __init__(self, h, marks=None, frame=False, label=""):
        super().__init__()
        self.h, self.marks, self.frame, self.label = h, marks, frame, label

    def wrap(self, aw, ah):
        self.width = aw
        return aw, self.h

    def draw(self):
        c = self.canv
        if self.frame:
            c.setStrokeColor(colors.HexColor("#777777"))
            c.setLineWidth(0.6)
            c.rect(0, 0.5 * cm, self.width - MARK_W - 4, self.h - 0.55 * cm)
        if self.marks is not None:
            c.setFont("Arial-Bold", 10.5)
            c.drawRightString(self.width, 0.05 * cm, f"[{self.marks}]")


class CalcLine(Flowable):
    """OCR calculation answer line, right-aligned:  'pH = ......................... unit  [2]'."""
    STYLE = ParagraphStyle("calc", fontName="Arial", fontSize=10.5, leading=13)

    def __init__(self, label, unit, marks):
        super().__init__()
        self.label = Paragraph(chem.pdf(label), self.STYLE) if label else None
        self.unit = Paragraph(chem.pdf(unit), self.STYLE) if unit else None
        self.marks = marks

    def wrap(self, aw, ah):
        self.width = aw
        return aw, 0.9 * cm

    def _w(self, para_):
        if para_ is None:
            return 0
        return min(pdfmetrics.stringWidth(re.sub(r"<[^>]+>", "", para_.text), "Arial", 10.5) + 4, 6 * cm)

    def draw(self):
        c = self.canv
        right = self.width - MARK_W
        y = 0.2 * cm
        uw = self._w(self.unit) + (4 if self.unit else 0)
        dots_w = 6.2 * cm
        x_dots = right - uw - dots_w
        if self.label:
            lw = self._w(self.label)
            self.label.wrap(lw + 10, 20)
            self.label.drawOn(c, x_dots - lw - 2, y - 2)
        c.setFont("Arial", 9)
        c.drawString(x_dots, y, "." * int(dots_w / pdfmetrics.stringWidth(".", "Arial", 9)))
        if self.unit:
            self.unit.wrap(uw + 10, 20)
            self.unit.drawOn(c, right - uw + 4, y - 2)
        c.setFont("Arial-Bold", 10.5)
        c.drawRightString(self.width, y + 1, f"[{self.marks}]")


class PlaceBox(Flowable):
    """Empty box in a flowchart for the candidate to fill in (a missing structure)."""
    def __init__(self, w=3.6 * cm, h=2.4 * cm):
        super().__init__()
        self.bw, self.bh = w, h

    def wrap(self, aw, ah):
        return self.bw, self.bh

    def draw(self):
        self.canv.setLineWidth(0.8)
        self.canv.rect(0, 0, self.bw, self.bh)


class CandidateBox(Flowable):
    """Rounded box with centre / candidate number squares and name lines (as on an exam cover)."""
    def wrap(self, aw, ah):
        self.width = aw
        return aw, 4.1 * cm

    def draw(self):
        c = self.canv
        w, h = self.width, 4.1 * cm
        c.setLineWidth(0.8)
        c.roundRect(0, 0, w, h, 8)
        c.setFont("Arial", 10.5)
        c.drawString(0.3 * cm, h - 0.7 * cm, "Please write clearly in black ink.")
        c.setFont("Arial", 10.5)
        y = h - 1.85 * cm
        c.drawString(0.3 * cm, y + 0.25 * cm, "Centre number")
        for i in range(5):
            c.rect(3.0 * cm + i * 0.8 * cm, y, 0.8 * cm, 0.8 * cm)
        c.drawString(8.7 * cm, y + 0.25 * cm, "Candidate number")
        for i in range(4):
            c.rect(w - 0.3 * cm - (4 - i) * 0.8 * cm, y, 0.8 * cm, 0.8 * cm)
        for k, lab in enumerate(("First name(s)", "Last name")):
            yy = 1.25 * cm - k * 0.75 * cm
            c.drawString(0.3 * cm, yy, lab)
            c.setLineWidth(0.5)
            c.line(3.0 * cm, yy - 0.05 * cm, w - 0.3 * cm, yy - 0.05 * cm)


class RuledPage(Flowable):
    """Lined additional-answer page with a margin for question numbers."""
    def __init__(self, h):
        super().__init__()
        self.h = h

    def wrap(self, aw, ah):
        self.width = aw
        return aw, min(self.h, ah - 2)

    def draw(self):
        c = self.canv
        c.setLineWidth(0.4)
        c.setStrokeColor(colors.HexColor("#888888"))
        n = int(self.h // (0.82 * cm))
        for i in range(n):
            y = self.h - (i + 1) * 0.82 * cm
            c.line(0, y, self.width, y)
        c.line(1.6 * cm, 0, 1.6 * cm, self.h)


class AnswerBox(Flowable):
    """'Your answer [  ]  [1]' for multiple choice."""
    def wrap(self, aw, ah):
        self.width = aw
        return aw, 1.05 * cm

    def draw(self):
        c = self.canv
        c.setFont("Arial", 10.5)
        c.drawString(0, 0.32 * cm, "Your answer")
        c.setLineWidth(0.8)
        c.rect(2.3 * cm, 0.05 * cm, 1.4 * cm, 0.85 * cm)
        c.setFont("Arial-Bold", 10.5)
        c.drawRightString(self.width, 0.32 * cm, "[1]")


class Hang(Flowable):
    """Draws `label` in the gutter to the left of the first flowable of an indented block."""
    def __init__(self, label, gutter, inner):
        super().__init__()
        self.label, self.gutter, self.inner = label, gutter, inner

    def wrap(self, aw, ah):
        self.w, self.h = self.inner.wrap(aw, ah)
        return self.w, self.h

    def split(self, aw, ah):
        parts = self.inner.split(aw, ah)
        if not parts:
            return []
        return [Hang(self.label, self.gutter, parts[0])] + list(parts[1:])

    def getSpaceBefore(self):
        return self.inner.getSpaceBefore()

    def draw(self):
        c = self.canv
        c.setFont("Arial-Bold", 10.5)
        c.drawString(-self.gutter, self.h - 10.6, self.label)
        self.inner.drawOn(c, 0, 0)


def indent_table(flowables, label, width):
    """Small blocks (multiple choice) that never break across pages: label + body in a table."""
    t = Table([[Paragraph(f"<b>{label}</b>", ST["body"]), flowables]], colWidths=[width, None])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def indent(flowables, label="", width=None, bold=True, star=False):
    """Indent `flowables` by `width` and hang `label` ("16", "(a)", "(i)") in the gutter."""
    from reportlab.platypus import Indenter
    lab = f"{label}{'*' if star else ''}"
    w = width or PART_W
    fl = list(flowables)
    while fl and isinstance(fl[0], Spacer):
        fl.pop(0)
    extra = 0
    for i, f in enumerate(fl):
        if isinstance(f, Indenter):
            extra += f.left
            continue
        if isinstance(f, Spacer):
            continue
        fl[i] = Hang(lab, w + extra, f)
        break
    return [Indenter(left=w)] + fl + [Indenter(left=-w)]


# ----------------------------------------------------------------------------- figures
def table_flow(t: T, avail, caption=""):
    data = [[para(h, "cellb") for h in t.header]] + [[para(c or "", "cell") for c in r] for r in t.rows]
    ncol = len(t.header)
    widths = [w * cm for w in t.widths] if t.widths else [min(avail / ncol, 5.2 * cm)] * ncol
    if t.blank:
        data = [data[0]] + [[para(c, "cell") if c else Spacer(1, 0.75 * cm) for c in r] for r in t.rows]
    tb = Table(data, colWidths=widths, hAlign="CENTER")
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#efefef")),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    out = [tb]
    if t.caption or caption:
        out.append(Spacer(1, 2))
        out.append(para(f"<b>{t.caption or caption}</b>", "cap"))
    return out


def image_flow(f, avail, scale=1.0):
    r = figures.render(f)
    if isinstance(f, S):
        w = r["w"] * 0.62 * scale
        h = r["h"] * 0.62 * scale
    elif isinstance(f, (Ax, TLC)):
        w = (9.0 * cm if isinstance(f, Ax) else r["w"] * 0.75) * scale
        h = w * r["h"] / r["w"]
    else:
        w = min(avail * 0.86, 15.5 * cm) * scale
        h = w * r["h"] / r["w"]
    if w > avail:
        h *= avail / w
        w = avail
    im = Image(r["png"], width=w, height=h)
    im.hAlign = "CENTER"
    out = [im]
    label = getattr(f, "label", "") or getattr(f, "caption", "")
    if label:
        out.append(para(f"<b>{label}</b>" if isinstance(f, S) else f"<b>{label}</b>", "cap"))
    return out


def scheme_flow(sc: Scheme, avail):
    cells = []
    for it in sc.items:
        if isinstance(it, S):
            r = figures.render(it)
            w, h = r["w"] * 0.55, r["h"] * 0.55
            im = Image(r["png"], width=w, height=h)
            cells.append([im] + ([para(f"<b>{it.label}</b>", "cap")] if it.label else []))
        elif isinstance(it, str) and it.startswith("->"):
            lab = it[2:].strip()
            cells.append([para(lab, ST["small"]) if lab else Spacer(1, 1), para("→", ParagraphStyle("arr", fontName="Arial", fontSize=22, leading=24, alignment=TA_CENTER))])
        elif isinstance(it, str) and it.startswith("box"):
            lab = it[4:].strip()
            cells.append([PlaceBox()] + ([para(f"<b>{lab}</b>", "cap")] if lab else []))
        else:
            cells.append([para(it)])
    tb = Table([cells], hAlign="CENTER")
    tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    out = [tb]
    if sc.caption:
        out.append(para(f"<b>{sc.caption}</b>", "cap"))
    return out


def figs_flow(figs, avail):
    out = []
    groups = []                      # consecutive structures are drawn side by side in one row
    for f in figs:
        if isinstance(f, S) and groups and isinstance(groups[-1], list):
            groups[-1].append(f)
        else:
            groups.append([f] if isinstance(f, S) else f)
    figs = []
    for g in groups:
        if isinstance(g, list) and len(g) > 1:
            row = [image_flow(f, avail / len(g)) for f in g]
            tb = Table([row], hAlign="CENTER")
            tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
            out += [Spacer(1, 4), tb, Spacer(1, 6)]
            continue
        f = g[0] if isinstance(g, list) else g
        out.append(Spacer(1, 4))
        if isinstance(f, T):
            out += table_flow(f, avail)
        elif isinstance(f, Scheme):
            out += scheme_flow(f, avail)
        else:
            out += image_flow(f, avail)
        out.append(Spacer(1, 6))
    return out


# ----------------------------------------------------------------------------- questions
def auto_lines(p: P):
    if p.lines is not None:
        return p.lines
    if p.lor:
        return 16
    return max(2, p.marks * 2 - (1 if p.marks >= 3 else 0))


def leaf_flow(p: P, avail):
    out = [para(p.text)] if p.text else []
    out += figs_flow(p.figs, avail)
    if p.after:
        out += [Spacer(1, 3), para(p.after)]
    out.append(Spacer(1, 4))
    if p.draw:
        words = (p.text or "") + " " + (p.after or "")
        frame = p.box if p.box is not None else bool(STRUCT_DRAW.search(words)) and not MECH.search(words)
        out.append(Box(p.draw * 0.8 * cm + (0.5 * cm if frame else 0), None if (p.unit is not None or p.lor) else p.marks, frame=frame))
    if p.unit is not None:       # calculation: blank working space, then a labelled answer line
        work = p.lines if p.lines is not None else (3 + 2 * p.marks if not p.draw else 0)
        if work:
            out.append(Spacer(1, work * 0.55 * cm))
        out.append(CalcLine(p.alabel or auto_label(p), p.unit, p.marks))
    elif not p.draw or p.lor:
        out.append(Lines(auto_lines(p) - (4 if p.draw else 0), p.marks))
    out.append(Spacer(1, 8))
    return out


STRUCT_DRAW = re.compile(r"\b(Draw|draw)\b[^.?]*\b(structure|structures|skeletal|displayed|formula|formulae|repeat unit|monomer|isomer|isomers|product|products)\b")
MECH = re.compile(r"mechanism|curly arrow|diagram|apparatus|profile|Boltzmann|dot-and-cross|graph", re.I)

LABELS = [
    (r"relative molecular mass|relative formula mass|\bM_r\b", "M_r ="), (r"relative atomic mass|\bA_r\b", "A_r ="), (r"mean titre", "mean titre ="),
    (r"pre-exponential", "A ="),
    (r"\bpercentage yield\b", "percentage yield ="), (r"\batom economy\b", "atom economy ="), (r"\bpercentage uncertainty\b", "percentage uncertainty ="),
    (r"\bpercentage\b", "percentage ="), (r"\bpH\b", "pH ="), (r"\bpK_a\b", "pK_a ="), (r"\bK_a\b", "K_a ="), (r"\bK_c\b", "K_c ="), (r"\bK_p\b", "K_p ="),
    (r"\bE_a\b|activation energy", "E_a ="), (r"\brate constant\b|\bk\b", "k ="), (r"\bhalf-life\b", "half-life ="), (r"\binitial rate\b|\brate\b", "rate ="),
    (r"lattice enthalpy", "lattice enthalpy ="), (r"electron affinity", "electron affinity ="), (r"∆_?cH|enthalpy change of combustion", "∆_cH ="),
    (r"∆_?fH|enthalpy change of formation", "∆_fH ="), (r"enthalpy change of neutralisation", "∆_neutH ="), (r"enthalpy change of solution", "∆_solH ="),
    (r"∆G|free.energy", "∆G ="), (r"∆S|entropy change", "∆S ="), (r"enthalpy change|∆H", "∆H ="), (r"\btemperature\b", "T ="),
    (r"\bvolume\b", "volume ="), (r"\bconcentration\b", "concentration ="), (r"\bmass\b", "mass ="), 
    (r"number of", "number ="), (r"\bratio\b", "ratio ="), (r"cell potential", "E_cell ="), (r"R_f", "R_f ="),
    (r"value of <i>x</i>|value of x|\bx\b", "x ="), (r"value of <i>n</i>|\bn\b", "n ="),
]


ASK = re.compile(r"\b(?:[Cc]alculate|[Dd]etermine|[Dd]educe|[Ff]ind|[Ww]ork out|[Ee]stimate)\s+(?:the\s+|a\s+)?([^.?]{0,70})")


def auto_label(p):
    t = (p.text or "") + " " + (p.after or "")
    m = ASK.search(t)
    if m:
        for pat, lab in LABELS:
            if re.search(pat, m.group(1)):
                return lab
    for pat, lab in LABELS:
        if re.search(pat, t):
            return lab
    return "answer ="


def part_flow(p: P, label, avail, sublabel=None):
    """(a) with optional (i)(ii)."""
    if p.subs:
        inner = [para(p.text)] if p.text else []
        inner += figs_flow(p.figs, avail - PART_W)
        if p.after:
            inner.append(para(p.after))
        for j, s in enumerate(p.subs):
            r = ["i", "ii", "iii", "iv", "v", "vi", "vii"][j]
            inner += indent(leaf_flow(s, avail - PART_W - SUB_W), f"({r})", SUB_W, star=s.lor)
        return indent(inner, label, PART_W, star=False)
    return indent(leaf_flow(p, avail - PART_W), label, PART_W, star=p.lor)


def question_flow(n, q: Q, avail, star=True):
    body = []
    if q.intro:
        body.append(para(q.intro))
    body += figs_flow(q.figs, avail - NUM_W)
    if q.intro or q.figs:
        body.append(Spacer(1, 6))
    if len(q.parts) == 1 and not q.parts[0].subs and not q.intro:
        body += leaf_flow(q.parts[0], avail - NUM_W)
        return indent(body, str(n), NUM_W, star=q.parts[0].lor and star)
    elif len(q.parts) == 1 and not q.parts[0].subs:
        body += leaf_flow(q.parts[0], avail - NUM_W)
    else:
        for i, p in enumerate(q.parts):
            body += part_flow(p, f"({'abcdefghijklmn'[i]})", avail - NUM_W)
    return indent(body, str(n), NUM_W, star=star and len(q.parts) == 1 and q.parts[0].lor and not q.parts[0].subs)


def mcq_flow(n, m: M, avail):
    w = avail - NUM_W
    body = [para(m.stem)]
    body += figs_flow(m.figs, w)
    if m.statements:
        st = [[para(f"<b>{i + 1}</b>"), para(s)] for i, s in enumerate(m.statements)]
        tb = Table(st, colWidths=[0.7 * cm, w - 0.7 * cm])
        tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
        body.append(Spacer(1, 3))
        body.append(tb)
    if m.after:
        body.append(para(m.after))
    body.append(Spacer(1, 4))
    if m.table_options:
        rows = [[para("")] + [para(f"<b>{h}</b>", "cellb") for h in m.table_options]]
        for L, o in zip("ABCD", m.options):
            rows.append([para(f"<b>{L}</b>")] + [para(c.strip(), "cell") for c in o.split("|")])
        tb = Table(rows, colWidths=[0.8 * cm] + [(w - 1.0 * cm) / len(m.table_options)] * len(m.table_options), hAlign="LEFT")
        tb.setStyle(TableStyle([("GRID", (1, 0), (-1, -1), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
        body.append(tb)
    else:
        rows = []
        for L, o in zip("ABCD", m.options):
            if o.startswith("smiles:"):
                rows.append([para(f"<b>{L}</b>"), image_flow(S(o[7:]), w * 0.6, 0.85)])
            else:
                rows.append([para(f"<b>{L}</b>"), para(o)])
        tb = Table(rows, colWidths=[0.8 * cm, w - 0.8 * cm], hAlign="LEFT")
        tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("ALIGN", (1, 0), (1, -1), "LEFT")]))
        body.append(tb)
    body.append(Spacer(1, 4))
    body.append(AnswerBox())
    body.append(Spacer(1, 10))
    return [indent_table(body, str(n), NUM_W)]


# ----------------------------------------------------------------------------- documents
class Doc(BaseDocTemplate):
    def __init__(self, path, footer, landscape_mode=False, total_pages=None, **kw):
        size = landscape(A4) if landscape_mode else A4
        super().__init__(path, pagesize=size, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM, **kw)
        self.footer = footer
        self.total_pages = total_pages
        fr = Frame(LM, BM, size[0] - LM - RM, size[1] - TM - BM, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=self._deco)])
        self.size = size

    def _deco(self, c, doc):
        c.saveState()
        w, h = self.size
        if doc.page > 1:
            c.setFont("Arial-Bold", 10.5)
            c.drawCentredString(w / 2, h - 1.0 * cm, str(doc.page))
        c.setFont("Arial", 7)
        c.setFillColor(colors.HexColor("#555555"))
        c.drawString(LM, 0.9 * cm, self.footer + "  ·  practice material written to the H432 specification, not an OCR publication")
        if self.total_pages and doc.page < self.total_pages and not getattr(self, "landscape_ms", False):
            c.setFillColor(colors.black)
            c.setFont("Arial-Bold", 10.5)
            c.drawRightString(w - RM, 0.95 * cm, "Turn over")
        c.restoreState()


def cover(paper, title, code, sub, minutes, total, star=True, pages=None):
    hrs = f"{minutes // 60} hour{'s' if minutes >= 120 else ''}" + (f" {minutes % 60} minutes" if minutes % 60 else "")
    big = ParagraphStyle("big", fontName="Arial-Bold", fontSize=22, leading=27)
    mid = ParagraphStyle("mid", fontName="Arial-Bold", fontSize=15, leading=19)
    out = [Spacer(1, 0.3 * cm), Paragraph(chem.pdf(sub), big), Spacer(1, 6), Paragraph("A Level Chemistry A", mid), Spacer(1, 8),
           Paragraph(f"<b>{code}</b>  {chem.pdf(title.split(': ', 1)[-1])}", ParagraphStyle("t3", fontName="Arial", fontSize=13, leading=17)), Spacer(1, 6)]
    if minutes:
        out += [para(f"<b>Time allowed: {hrs}</b>"), Spacer(1, 0.5 * cm)]
    boxes = Table([[para("<b>You must have:</b><br/>• the Data Sheet for Chemistry A<br/><br/><b>You can use:</b><br/>• a scientific or graphical calculator<br/>• an HB pencil")]],
                  colWidths=[9.0 * cm], hAlign="LEFT")
    boxes.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 10), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
    out += [boxes, Spacer(1, 0.6 * cm), CandidateBox(), Spacer(1, 0.5 * cm)]
    instr = ("<b>INSTRUCTIONS</b><br/>• Use black ink. You can use an HB pencil, but only for graphs and diagrams.<br/>"
             "• Write your answer to each question in the space provided.<br/>• Answer <b>all</b> the questions.<br/>"
             "• Where appropriate, your answer should be supported with working. Marks might be given for using a correct method, even if your answer is wrong.<br/><br/>"
             f"<b>INFORMATION</b><br/>• The total mark for this paper is <b>{total}</b>.<br/>• The marks for each question are shown in brackets <b>[ ]</b>.<br/>"
             + ("• Quality of extended response will be assessed in questions marked with an asterisk (*).<br/>" if star else "")
             + (f"• This document has <b>{pages}</b> pages.<br/>" if pages else "") +
             "<br/><b>ADVICE</b><br/>• Read each question carefully before you start your answer.")
    out += [para(instr), Spacer(1, 0.6 * cm),
            para("<font size=7.5 color='#555555'>Written for revision to the OCR A Level Chemistry A (H432) specification. This is not an OCR paper; "
                 "real past papers are available free from ocr.org.uk.</font>")]
    out.append(PageBreak())
    return out


def _paper_story(title, code, sub, minutes, total, mcqs, questions, start, star, pages):
    avail = PAGE_W - LM - RM
    story = cover(None, title, code, sub, minutes, total, star, pages)
    n = start
    if mcqs:
        story += [para("<b>SECTION A</b>", "center"), Spacer(1, 4),
                  para("You should spend a maximum of 20 minutes on this section.<br/>Write your answer to each question in the box provided."),
                  Spacer(1, 10)]
        for m in mcqs:
            story += mcq_flow(n, m, avail)
            n += 1
        story += [PageBreak(), para("<b>SECTION B</b>", "center"), Spacer(1, 8)]
    for q in questions:
        story.append(CondPageBreak(7 * cm))
        story += question_flow(n, q, avail)
        story.append(Spacer(1, 6))
        n += 1
    story += [Spacer(1, 12), para("<b>END OF QUESTION PAPER</b>", "center"), PageBreak(),
              para("<b>ADDITIONAL ANSWER SPACE</b>", "center"), Spacer(1, 6),
              para("If you need extra space use these lined pages. The question numbers must be clearly shown in the margin."), Spacer(1, 8),
              RuledPage(PAGE_H - TM - BM - 3.2 * cm)]
    return story


def build_paper(path, title, code, sub, minutes, total, mcqs, questions, start=1, footer="", star=True):
    import io
    probe = Doc(io.BytesIO(), footer or code)
    probe.build(_paper_story(title, code, sub, minutes, total, mcqs, questions, start, star, 99))
    pages = probe.page
    doc = Doc(path, footer or code, total_pages=pages)
    doc.build(_paper_story(title, code, sub, minutes, total, mcqs, questions, start, star, pages))


# ----------------------------------------------------------------------------- mark schemes
GUIDE = re.compile(r"^(ALLOW\b|IGNORE\b|DO NOT ALLOW\b|Note:|NOTE:|ECF\b|Award\b|Answer must)")


def split_ms(ms):
    pts, guide = [], []
    for s in ms:
        (guide if GUIDE.match(s) else pts).append(s)
    return pts, guide


def leaf_ms_rows(label, p: P, w_ans, w_guid):
    pts, guide = split_ms(p.ms)
    ans = []
    if p.lor:
        ans.append(para("<b>Level of response question - indicative scientific points:</b>", "msc"))
        for s in pts:
            ans.append(para("• " + s, "msc"))
        lv = p.levels or LOR_LEVELS
        guide = [f"<b>Level 3 (5-6 marks)</b>: {lv[0]}", f"<b>Level 2 (3-4 marks)</b>: {lv[1]}", f"<b>Level 1 (1-2 marks)</b>: {lv[2]}",
                 "<b>0 marks</b>: no response or no response worthy of credit."] + guide
    else:
        if p.answer:
            ans.append(para(f"<b>FIRST CHECK THE ANSWER ON THE ANSWER LINE</b><br/>If answer = {p.answer} award {p.marks} marks", "msc"))
            ans.append(Spacer(1, 3))
        anyn = len(pts) > p.marks and not p.answer
        if anyn:
            ans.append(para(f"<b>Any {p.marks} from:</b>", "msc"))
        for s in pts:
            ans.append(para(s + " ✓".replace("✓", "<font name='Sym'>✓</font>"), "msc"))
    g = [para(x, "msc") for x in guide] or [para("", "msc")]
    return [para(f"<b>{label}</b>", "msb"), ans, para(f"<b>{p.marks}</b>", "msb"), g]


LOR_LEVELS = [
    "Covers all three strands of the indicative content in detail. There is a well-developed line of reasoning which is clear and logically structured. "
    "The information presented is relevant and substantiated.",
    "Covers two strands in detail, or all three with some omissions. There is a line of reasoning presented with some structure. "
    "The information presented is in the most part relevant and supported by some evidence.",
    "Covers one strand in detail, or makes a simple attempt at two or more strands. The information is basic and communicated in an unstructured way; "
    "it may not be clear how the points relate.",
]


def ms_rows(n, q: Q, w):
    rows = []
    if len(q.parts) == 1 and not q.parts[0].subs:
        rows.append(leaf_ms_rows(f"{n}", q.parts[0], *w))
        return rows
    for i, p in enumerate(q.parts):
        L = "abcdefghijklmn"[i]
        if p.subs:
            for j, s in enumerate(p.subs):
                r = ["i", "ii", "iii", "iv", "v", "vi", "vii"][j]
                rows.append(leaf_ms_rows(f"{n} ({L}) ({r})" if (i == 0 and j == 0) or j == 0 else f"({r})", s, *w))
        else:
            rows.append(leaf_ms_rows(f"{n} ({L})", p, *w))
    return rows


def build_ms(path, title, sub, mcqs, questions, start=1, footer=""):
    doc = Doc(path, footer or title, landscape_mode=True)
    W = landscape(A4)[0] - LM - RM
    widths = [2.4 * cm, W * 0.47, 1.4 * cm, W - 2.4 * cm - W * 0.47 - 1.4 * cm]
    story = [para(title, "h1"), Spacer(1, 4), para(sub), Spacer(1, 10)]
    n = start
    if mcqs:
        rows = [[para("<b>Question</b>", "msb"), para("<b>Answer</b>", "msb"), para("<b>Marks</b>", "msb"), para("<b>Guidance</b>", "msb")]]
        for m in mcqs:
            rows.append([para(f"<b>{n}</b>", "msb"), para(f"<b>{m.answer}</b>", "msb"), para("1", "msc"), para(m.why or "", "msc")])
            n += 1
        rows.append([para("", "msc"), para("<b>Total</b>", "msb"), para(f"<b>{len(mcqs)}</b>", "msb"), para("", "msc")])
        tb = Table(rows, colWidths=widths, repeatRows=1)
        tb.setStyle(_ms_style())
        story += [para("<b>Section A</b>", "h2"), Spacer(1, 4), tb, PageBreak(), para("<b>Section B</b>", "h2"), Spacer(1, 4)]
    for q in questions:
        rows = [[para("<b>Question</b>", "msb"), para("<b>Answer</b>", "msb"), para("<b>Marks</b>", "msb"), para("<b>Guidance</b>", "msb")]]
        rows += ms_rows(n, q, widths[1:4:2])
        rows.append([para("", "msc"), para("<b>Total</b>", "msb"), para(f"<b>{q.marks}</b>", "msb"), para("", "msc")])
        tb = Table(rows, colWidths=widths, repeatRows=1)
        tb.setStyle(_ms_style())
        story += [tb, Spacer(1, 10)]
        n += 1
    doc.build(story)


def _ms_style():
    return TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                       ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6")),
                       ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)])
