"""Parse every OCR H432 question paper and mark scheme in official-papers/.

For each paper it finds every question / lettered part / roman sub-part, the marks on
each, the page and y-position where each starts, the text of each leaf part, and the
matching rows of the mark scheme.  Totals are checked against the paper total
(100 for H432/01 and /02, 70 for /03).

    python tools/past.py            -> data/past.json  (+ prints a per-paper check)
    python tools/past.py --crops    -> also renders past/img/*.png crops

Crops: one PNG per Section A question and one per lettered part of a Section B question
(the question's stem is included above the part so it reads on its own), plus one PNG per
mark-scheme block.
"""
import json, os, re, sys, io
import pymupdf
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
NONUM = os.path.join(ROOT, "past", "nonum")   # same crops with the OCR question numbers blanked (for renumbered PDFs)
TOTALS = {"01": 100, "02": 100, "03": 70}
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]
LETTERS = "abcdefghij"
SERIES_ORDER = ["SAM", "JUN17", "JUN18", "JUN19", "NOV20", "NOV21", "JUN22", "JUN23", "JUN24", "JUN25"]


def series_label(s):
    if s == "SAM":
        return "Sample paper"
    return {"JUN": "June", "NOV": "November"}[s[:3]] + " 20" + s[3:]


def spans(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"].strip()
                if t:
                    x0, y0, x1, y1 = s["bbox"]
                    out.append({"t": t, "x": x0, "y": y0, "x1": x1, "y1": y1,
                                "bold": bool(s["flags"] & 16) or "Bold" in s["font"], "size": s["size"]})
    out.sort(key=lambda s: (round(s["y"] / 3), s["x"]))
    # question numbers printed as stacked digits ("1" above "8" = 18) in some mark schemes
    digits = [s for s in out if s["bold"] and re.fullmatch(r"\d", s["t"]) and s["x"] < 140]
    drop = set()
    for a in digits:
        for b in digits:
            if b is not a and abs(b["x"] - a["x"]) < 2.5 and 9 < b["y"] - a["y"] < 14.5 and id(b) not in drop and id(a) not in drop:
                a["t"] = a["t"] + b["t"]
                a["stack"] = True
                drop.add(id(b))
    return [s for s in out if id(s) not in drop]


# ----------------------------------------------------------------------------- question papers
def parse_qp(path, paper):
    doc = pymupdf.open(path)
    markers, marks, texts = [], [], []     # markers: (page, y, x, kind, value)
    q, part, sub = 0, None, None
    end = False
    sectA = paper in ("01", "02")
    for pn, page in enumerate(doc):
        if end:
            break
        H = page.rect.height
        ss = spans(page)
        full = " ".join(s["t"] for s in ss)
        if pn == 0 or "BLANK PAGE" in full and len(ss) < 12:
            continue
        if re.search(r"ADDITIONAL ANSWER SPACE|EXTRA ANSWER SPACE", full) and q > 3:
            break
        for s in ss:
            if s["y"] < 50 or s["y"] > H - 60:
                continue
            t = s["t"]
            if "END OF QUESTION PAPER" in t:
                end = True
                break
            # marks
            mm = re.search(r"\[(\d{1,2})\]\s*$", t)
            if mm and s["x1"] > 470:
                marks.append((pn, s["y"], int(mm.group(1)), (q, part, sub)))
                continue
            if s["bold"] and s["x"] < 115:
                lead = re.match(r"^((?:\s*(?:\d{1,2}\*?|\([a-j]\)\*?|\((?:i|ii|iii|iv|v|vi|vii|viii)\)\*?)(?=\s|$))+)", t)
                toks = re.findall(r"\d{1,2}\*?|\([a-j]\)\*?|\((?:i|ii|iii|iv|v|vi|vii|viii)\)\*?", lead.group(1)) if lead else []
                rest = t[lead.end():].strip() if lead else t
                if toks:
                    consumed = False
                    for tok in toks:
                        star = tok.endswith("*")
                        tok = tok.rstrip("*")
                        if tok.isdigit() and s["x"] < 62 and int(tok) == q + 1:
                            q, part, sub = q + 1, None, None
                            markers.append((pn, s["y"], s["x"], "q", q, star)); consumed = True
                        elif tok.startswith("(") and tok[1:-1] in LETTERS and len(tok) == 3 and q:
                            nxt = "a" if part is None else LETTERS[min(LETTERS.index(part) + 1, len(LETTERS) - 1)]
                            if tok[1] == nxt:
                                part, sub = nxt, None
                                markers.append((pn, s["y"], s["x"], "p", part, star)); consumed = True
                        elif tok.startswith("(") and tok[1:-1] in ROMAN and q:
                            r = tok[1:-1]
                            nxt = "i" if sub is None else ROMAN[min(ROMAN.index(sub) + 1, len(ROMAN) - 1)]
                            if r == nxt:
                                sub = r
                                markers.append((pn, s["y"], s["x"], "s", sub, star)); consumed = True
                    if consumed:
                        if rest and q:
                            texts.append(((q, part, sub), rest))
                        continue
            if q:
                texts.append(((q, part, sub), t))
    doc.close()
    # leaves
    leaves = {}
    order = []
    cur = [0, None, None]
    for m in markers:
        pn, y, x, kind, val, star = m
        if kind == "q":
            cur = [val, None, None]
        elif kind == "p":
            cur = [cur[0], val, None]
        else:
            cur = [cur[0], cur[1], val]
        key = tuple(cur)
        leaves[key] = {"q": cur[0], "part": cur[1], "sub": cur[2], "page": pn, "y": y, "marks": 0, "star": star, "text": ""}
        order.append(key)
    for pn, y, mk, key in marks:
        if key in leaves:
            leaves[key]["marks"] += mk
        else:   # marks before any sub-marker (rare): attach to nearest ancestor present
            for k in (key, (key[0], key[1], None), (key[0], None, None)):
                if k in leaves:
                    leaves[k]["marks"] += mk
                    break
    for key, t in texts:
        if key in leaves:
            leaves[key]["text"] += " " + t
    # inherit stars from ancestors ("17 (b)*" marks a 6-mark LoR part)
    out = [leaves[k] for k in order]
    return out, markers


# ----------------------------------------------------------------------------- mark schemes
def parse_ms(path):
    """Return {(q, part, sub): [(page, y_top, y_bottom_hint)], ...} plus MCQ answers."""
    doc = pymupdf.open(path)
    markers = []
    answers = {}
    q, part, sub = 0, None, None
    started = False
    for pn, page in enumerate(doc):
        ss = spans(page)
        W, H = page.rect.width, page.rect.height
        full = " ".join(s["t"] for s in ss)
        if not started:
            if pn > 2 and any(x["t"] == "Question" and x["bold"] and x["y"] < 140 for x in ss) and re.search(r"\b(Answer|Key)\b", full):
                started = True
            else:
                continue
        hx = [s["x"] for s in ss if s["t"] == "Question" and s["bold"] and s["y"] < 140]
        limit = (hx[0] + 75) if hx else 140
        for s in ss:
            if s["y"] < 52 or s["y"] > H - 30:
                continue
            if not (s["bold"] and s["x"] < limit):
                continue
            t = s["t"]
            toks = re.findall(r"\d{1,2}\*?|\([a-j]\)\*?|\((?:i|ii|iii|iv|v|vi|vii|viii)\)\*?", t)
            if not toks or "".join(toks).replace(" ", "") != t.replace(" ", ""):
                continue
            for tok in toks:
                tok = tok.rstrip("*")
                if tok.isdigit():
                    v = int(tok)
                    if v == q + 1 or (v == q and part is not None and False):
                        q, part, sub = v, None, None
                        markers.append((pn, s["y"], "q", q, s["x"], 27 if s.get("stack") else 13))
                        # MCQ answer letter on the same row
                        if q <= 15:
                            row = [x for x in ss if abs(x["y"] - s["y"]) < 8 and x["x"] > s["x1"] + 5 and x["x"] < W * 0.7]
                            letters = [x["t"] for x in row if re.fullmatch(r"[A-D]", x["t"])]
                            if letters:
                                answers[q] = letters[0]
                            elif any(re.search(r"regardless|issue with this question", x["t"]) for x in row):
                                answers[q] = "void"
                elif tok[1:-1] in LETTERS and len(tok) == 3 and q:
                    nxt = "a" if part is None else LETTERS[min(LETTERS.index(part) + 1, len(LETTERS) - 1)]
                    if tok[1] == nxt:
                        part, sub = nxt, None
                        markers.append((pn, s["y"], "p", part))
                elif tok[1:-1] in ROMAN and q:
                    r = tok[1:-1]
                    nxt = "i" if sub is None else ROMAN[min(ROMAN.index(sub) + 1, len(ROMAN) - 1)]
                    if r == nxt:
                        sub = r
                        markers.append((pn, s["y"], "s", sub))
    n_pages = len(doc)
    doc.close()
    return markers, answers, n_pages


# ----------------------------------------------------------------------------- crops
def region_list(markers_pos, start_idx, stop_pred, doc, top=52, bottom_pad=72, skip_blank=True):
    """Regions from marker[start_idx] to the first later marker satisfying stop_pred
    (or the end of the content)."""
    pn0, y0 = markers_pos[start_idx][0], markers_pos[start_idx][1]
    end = None
    for m in markers_pos[start_idx + 1:]:
        if stop_pred(m):
            end = (m[0], m[1])
            break
    regs = []
    last_page = end[0] if end else min(pn0 + 3, len(doc) - 1)
    for pn in range(pn0, last_page + 1):
        page = doc[pn]
        H = page.rect.height
        ys = y0 - 4 if pn == pn0 else top
        ye = (end[1] - 4) if (end and pn == end[0]) else H - bottom_pad
        if ye - ys < 12:
            continue
        txt = page.get_text("text", clip=pymupdf.Rect(0, ys, page.rect.width, ye))
        if regs and re.search(r"(ADDITIONAL|EXTRA) ANSWER SPACE", page.get_text()):   # spare lined pages after the last question
            break
        if skip_blank and ("BLANK PAGE" in txt or not txt.strip()):
            continue
        if "END OF QUESTION PAPER" in txt:
            # trim at the END line
            for s in spans(page):
                if "END OF QUESTION PAPER" in s["t"]:
                    ye = s["y"] - 6
        regs.append((pn, ys, ye))
    return regs


def trim_bottom(img, pad=10):
    """Trim trailing white space (keeps answer lines, which are grey/dotted)."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    last = h - 1
    while last > 0:
        row_dark = any(px[x, last] < 200 for x in range(0, w, 3))
        if row_dark:
            break
        last -= 1
    return img.crop((0, 0, w, min(h, last + pad)))


def render(doc, regs, path, x0=30, x1=None, zoom=1.5):
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        xr = x1 or page.rect.width - 25
        ye = min(ye, page.rect.height)
        if ye - ys < 6:
            continue
        pix =page.get_pixmap(clip=pymupdf.Rect(x0, ys, xr, ye), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        ims.append(Image.open(io.BytesIO(pix.tobytes("png"))))
    if not ims:
        return None
    ims = [trim_bottom(im) for im in ims]
    W = max(i.width for i in ims)
    gap = 10
    Ht = sum(i.height for i in ims) + gap * (len(ims) - 1)
    canvas = Image.new("L", (W, Ht), 255)
    y = 0
    for i, im in enumerate(ims):
        canvas.paste(im, (0, y))
        y += im.height
        if i < len(ims) - 1:
            for x in range(0, W, 8):   # dashed page-break rule
                for dx in range(4):
                    if x + dx < W:
                        canvas.putpixel((x + dx, y + gap // 2), 190)
            y += gap
    canvas = canvas.quantize(colors=16)
    canvas.save(path, optimize=True)
    return canvas.size


# ----------------------------------------------------------------------------- earlier parts as context
DOTS_ONLY = re.compile(r"^[\s.\u2026_\u00b7]{4,}$")


def mask_answer_space(doc):
    """White out dotted answer lines and OCR's page furniture so a context block keeps only the printed question."""
    for page in doc:
        for s in spans(page):
            if DOTS_ONLY.match(s["t"]) or re.match(r"(TURN OVER|PLEASE TURN OVER|Turn over|\u00a9 OCR|Additional answer space)", s["t"]):
                page.draw_rect(pymupdf.Rect(s["x"] - 1, s["y"] - 1, s["x1"] + 1, s["y1"] + 1), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)


def blank_numbers(doc, markers):
    """Paint out every question number (parse_qp's markers)."""
    for m in markers:
        if m[3] == "q":
            w = 7.0 * len(str(m[4])) + (6 if m[5] else 0)
            doc[m[0]].draw_rect(pymupdf.Rect(m[2] - 3, m[1] - 2, m[2] + w + 2, m[1] + 14), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)


def blank_page_turns(doc):
    """OCR's own page-turn notes make no sense in a renumbered paper."""
    for pg in doc:
        for txt in ("TURN OVER FOR", "PLEASE TURN OVER", "Turn over for"):
            for r in pg.search_for(txt):
                pg.draw_rect(pymupdf.Rect(30, r.y0 - 2, pg.rect.width - 25, r.y1 + 2), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)


def squeeze_white(img, keep=14, thresh=235):
    """Collapse every run of blank rows taller than `keep` px to `keep` px."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    blank = [all(px[x, y] >= thresh for x in range(0, w, 2)) for y in range(h)]
    rows, y = [], 0
    while y < h:
        if blank[y]:
            y2 = y
            while y2 < h and blank[y2]:
                y2 += 1
            rows.append((y, min(y2, y + keep)))
            y = y2
        else:
            y2 = y
            while y2 < h and not blank[y2]:
                y2 += 1
            rows.append((y, y2))
            y = y2
    out = Image.new("L", (w, sum(b - a for a, b in rows)), 255)
    yy = 0
    for a, b in rows:
        out.paste(g.crop((0, a, w, b)), (0, yy))
        yy += b - a
    return out


def _font(size):
    from PIL import ImageFont
    for f in ("arialbd.ttf", "arial.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def render_context(doc, regs, qn, part, x0=30, zoom=1.5, label=None):
    """The question up to this part, shaded, under a label - or None."""
    from PIL import ImageDraw
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        ye = min(ye, page.rect.height)
        if ye - ys < 6:
            continue
        pix = page.get_pixmap(clip=pymupdf.Rect(x0, ys, page.rect.width - 25, ye), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        im = squeeze_white(Image.open(io.BytesIO(pix.tobytes("png"))))
        if im.height > 4:
            ims.append(trim_bottom(im))
    if not ims:
        return None
    W = max(i.width for i in ims)
    label = label or f"Context: {'Question ' + str(qn) if qn else 'this question'} before part ({part}) - read it, answer only part ({part})"
    lab_h, pad = 38, 10
    H = lab_h + sum(i.height for i in ims) + pad * (len(ims) + 1)
    canvas = Image.new("L", (W, H), 255)
    y = lab_h + pad
    for im in ims:
        canvas.paste(im, (0, y))
        y += im.height + pad
    shade = canvas.point(lambda v: 236 if v >= 250 else int(v * 0.9 + 236 * 0.1) if v > 120 else v)   # light grey wash
    d = ImageDraw.Draw(shade)
    d.rectangle((0, 0, W - 1, lab_h), fill=90)
    d.text((10, 9), label, fill=255, font=_font(18))
    d.rectangle((0, 0, W - 1, H - 1), outline=120, width=2)
    return shade


def stack_and_save(top, path_body, gap=16):
    """Put the context block above the part crop already saved at path_body."""
    body = Image.open(path_body).convert("L")
    W = max(top.width, body.width)
    out = Image.new("L", (W, top.height + gap + body.height), 255)
    out.paste(top, (0, 0))
    out.paste(body, (0, top.height + gap))
    out.quantize(colors=16).save(path_body, optimize=True)
    return out.size


# ----------------------------------------------------------------------------- main
def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(r"OCR-H432-(0[123])-(QP|MS|ER)-([A-Z]{3}\d{2})\.pdf$", n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
        m = re.match(r"OCR-H432-(0[123])-SAM\.pdf$", n)
        if m:
            out.setdefault((m.group(1), "SAM"), {})["QP"] = n
            out[(m.group(1), "SAM")]["MS"] = n
    return out


def sam_split(path):
    """The sample assessment material PDF holds the QP then the MS; return the MS start page."""
    doc = pymupdf.open(path)
    for pn, page in enumerate(doc):
        t = page.get_text()
        if pn > 5 and re.search(r"MARK SCHEME|Mark Scheme", t) and "Duration" in t:
            doc.close()
            return pn
    for pn, page in enumerate(doc):
        if pn > 5 and re.search(r"\bMark [Ss]cheme\b", page.get_text()[:400]):
            doc.close()
            return pn
    doc.close()
    return None


def main():
    crops = "--crops" in sys.argv
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(NONUM, exist_ok=True)
    allp = []
    ok = True
    for (paper, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], SERIES_ORDER.index(kv[0][1]))):
        if "QP" not in fs or series == "SAM":
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        leaves, markers = parse_qp(qp_path, paper)
        total = sum(l["marks"] for l in leaves)
        flag = "OK" if total == TOTALS[paper] else "!!"
        if flag != "OK":
            ok = False
        nq = max((l["q"] for l in leaves), default=0)
        ms_markers, answers, msn = ([], {}, 0)
        if "MS" in fs:
            ms_markers, answers, msn = parse_ms(os.path.join(SRC, fs["MS"]))
        print(f"{flag} H432/{paper} {series:6s} questions={nq:2d} leaves={len(leaves):3d} marks={total:3d}/{TOTALS[paper]}  "
              f"ms_markers={len(ms_markers)} mcq_answers={len(answers)}")
        rec = {"paper": paper, "series": series, "label": series_label(series), "qp": fs["QP"], "ms": fs.get("MS"),
               "er": fs.get("ER"), "total": total, "leaves": leaves, "answers": answers, "items": []}
        # ---- group leaves into crop items: MCQ = whole question, Section B = lettered part
        doc = pymupdf.open(qp_path)
        mpos = [(m[0], m[1], m[3], m[4]) for m in markers]   # page, y, kind, val
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        # copies with every question number painted out, for the renumbered (01, 02 ...) PDFs
        docnn = pymupdf.open(qp_path)
        blank_numbers(docnn, markers)
        blank_page_turns(docnn)
        # context copies: answer lines whited out (doccx), and the same with question numbers painted out (doccxn)
        doccx = pymupdf.open(qp_path)
        mask_answer_space(doccx)
        doccxn = pymupdf.open(qp_path)
        blank_numbers(doccxn, markers)
        mask_answer_space(doccxn)
        msnn = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        if msnn is not None:
            for m in ms_markers:
                if m[2] == "q":
                    w = 6.6 * len(str(m[3]))
                    msnn[m[0]].draw_rect(pymupdf.Rect(m[4] - 2, m[1] - 2, m[4] + w + 2, m[1] + m[5] + 1), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
        mspos = [(m[0], m[1], m[2], m[3]) for m in ms_markers]
        for i, m in enumerate(mpos):
            kind = m[2]
            if kind == "q":
                qn = m[3]
                has_parts = i + 1 < len(mpos) and mpos[i + 1][2] == "p"
                if has_parts:
                    continue
                item = {"q": qn, "part": None, "mcq": paper != "03" and qn <= 15 and not has_parts}
                regs = region_list(mpos, i, lambda x: x[2] == "q", doc)
            elif kind == "p":
                # which question owns this part
                qn = next(x[3] for x in reversed(mpos[:i + 1]) if x[2] == "q")
                item = {"q": qn, "part": m[3], "mcq": False}
                qi = max(j for j in range(i + 1) if mpos[j][2] == "q")
                if m[3] != "a":
                    # everything printed before this part (stem + earlier parts) goes above it as context
                    regs = region_list(mpos, i, lambda x: x[2] in ("q", "p"), doc)
                    item["context"] = region_list(mpos, qi, lambda x, _m=m: x == _m, doc)
                else:
                    # part (a) runs straight on from the question's own introduction, so crop from the question number
                    regs = region_list(mpos, qi, lambda x, _m=m: x[2] in ("q", "p") and x != _m, doc)
                    item["context"] = []
                item["stem_included"] = bool(item["context"])
            else:
                continue
            ls = [l for l in leaves if l["q"] == item["q"] and (item["part"] is None or l["part"] == item["part"])]
            item["marks"] = sum(l["marks"] for l in ls)
            item["star"] = any(l["star"] for l in ls)
            item["subs"] = [{"sub": l["sub"], "marks": l["marks"], "text": re.sub(r"\s+", " ", l["text"]).strip()} for l in ls]
            item["page"] = regs[0][0] + 1 if regs else m[0] + 1
            item["id"] = f"{paper}-{series}-{item['q']}{item['part'] or ''}"
            ctx = item.pop("context", [])
            if crops and regs:
                item["img"] = f"{item['id']}.png"
                item["size"] = render(doc, regs, os.path.join(IMG, item["img"]))
                render(docnn, regs, os.path.join(NONUM, item["img"]))
                if ctx:
                    c1 = render_context(doccx, ctx, item["q"], item["part"])
                    c2 = render_context(doccxn, ctx, "", item["part"])
                    if c1 is not None:
                        item["size"] = stack_and_save(c1, os.path.join(IMG, item["img"]))
                    if c2 is not None:
                        stack_and_save(c2, os.path.join(NONUM, item["img"]))
            if ctx:
                item["context_pages"] = sorted({r[0] + 1 for r in ctx})
            # mark scheme block
            if msdoc is not None and mspos:
                idx = None
                for j, mm in enumerate(mspos):
                    if mm[2] == "q" and mm[3] == item["q"]:
                        idx = j
                        if item["part"] is None:
                            break
                        for k in range(j + 1, len(mspos)):
                            if mspos[k][2] == "q":
                                break
                            if mspos[k][2] == "p" and mspos[k][3] == item["part"]:
                                idx = k
                                break
                        break
                if idx is not None:
                    level = mspos[idx][2]
                    stop = (lambda x: x[2] == "q") if level == "q" else (lambda x: x[2] in ("q", "p"))
                    mregs = region_list(mspos, idx, stop, msdoc, top=50, bottom_pad=48, skip_blank=False)
                    # MS pages repeat the "Question Answer Marks Guidance" header: start just below it
                    item["ms_page"] = mregs[0][0] + 1 if mregs else None
                    if crops and mregs and not item["mcq"]:
                        item["ms_img"] = f"{item['id']}-ms.png"
                        fixed = []
                        for pn, ys, ye in mregs:
                            if pn != mregs[0][0]:
                                ys = _ms_body_top(msdoc[pn])
                            fixed.append((pn, ys, ye))
                        render(msdoc, fixed, os.path.join(IMG, item["ms_img"]), x0=40, zoom=1.25)
                        render(msnn, fixed, os.path.join(NONUM, item["ms_img"]), x0=40, zoom=1.25)
            if item["mcq"]:
                item["answer"] = answers.get(item["q"])
            rec["items"].append(item)
        doc.close()
        docnn.close()
        doccx.close()
        doccxn.close()
        if msdoc:
            msdoc.close()
            msnn.close()
        allp.append(rec)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print("all totals OK" if ok else "SOME TOTALS WRONG")


def _ms_body_top(page):
    for s in spans(page):
        if s["t"] in ("Question", "Answer", "Marks", "Guidance") and s["y"] < 140:
            return s["y1"] + 4
    return 50


if __name__ == "__main__":
    main()
