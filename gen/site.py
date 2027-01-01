"""Static HTML site generator.  All interactivity (progress, MCQ checking, filters, exam
timer, quick-fire, search) is in site/app.js; state lives in localStorage, so the site works
from plain files with no server."""
import html as H, json, os, re
from bank.topics import TOPICS, BY_SLUG, MODULES, PAPERS
from . import chem, figures, why
from .model import T, S, Scheme, C, Sp, P, Q, M, Note
from .pdf import split_ms, LOR_LEVELS, auto_label
from .pastidx import letters

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii"]
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%23c0612b%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M9 2.8h6%22/%3E%3Cpath d=%22M10 3v6.2L4.6 18.4A1.8 1.8 0 0 0 6.2 21h11.6a1.8 1.8 0 0 0 1.6-2.6L14 9.2V3%22/%3E%3Cpath d=%22M7.2 15h9.6%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 2.8h6"/><path d="M10 3v6.2L4.6 18.4A1.8 1.8 0 0 0 6.2 21h11.6a1.8 1.8 0 0 0 1.6-2.6L14 9.2V3"/><path d="M7.2 15h9.6"/></svg>'  # subject icon, shared with the Stanley Studying Section hub


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return chem.html(s)


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return (f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}'
            + (f" {DL[d]}" if label else "") + "</span>")


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("practice.html", "Quick-fire", "practice"), ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · OCR A Level Chemistry A</title><link rel="stylesheet" href="{r}style.css">{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="OCR A Level Chemistry A" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>Chemistry A · H432</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for OCR A Level Chemistry A (H432). Practice questions, mock papers and mark schemes on this site are original,
written to the OCR specification; they are not OCR material. Real past papers, mark schemes and examiners' reports are © OCR and are reproduced for
private revision with links to <a href="https://www.ocr.org.uk/qualifications/as-and-a-level/chemistry-a-h032-h432-from-2015/">ocr.org.uk</a>.
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ""
    if crumbs:
        cr = '<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>"
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure><table class="dt"><tr>{head}</tr>{rows}</table>{cap}</figure>'
    if isinstance(f, Scheme):
        parts = []
        for it in f.items:
            if isinstance(it, S):
                rr = figures.render(it)
                lab = f"<div><b>{fmt(it.label)}</b></div>" if it.label else ""
                parts.append(f'<div class="it"><img src="{r}fig/{rr["svg"]}" width="{int(rr["w"] * .85)}" alt="structure">{lab}</div>')
            elif isinstance(it, str) and it.startswith("->"):
                parts.append(f'<div class="arrow"><span>{fmt(it[2:].strip())}</span><b>→</b></div>')
            elif isinstance(it, str) and it.startswith("box"):
                lab = it[4:].strip()
                parts.append(f'<div class="it"><div class="fillbox"></div>{"<div><b>" + fmt(lab) + "</b></div>" if lab else ""}</div>')
            else:
                parts.append(f'<div class="it">{fmt(it)}</div>')
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure><div class="scheme">{"".join(parts)}</div>{cap}</figure>'
    rr = figures.render(f)
    if isinstance(f, S):
        lab = f"<figcaption>{fmt(f.label)}</figcaption>" if f.label else ""
        return f'<figure><span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{rr["w"]}" alt="structure"></span>{lab}</figure>'
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if getattr(f, "caption", "") else ""
    return f'<figure><span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 640)}" alt="figure" loading="lazy"></span>{cap}</figure>'


def figs_html(figs, r):
    if not figs:
        return ""
    out, run = [], []
    for f in list(figs) + [None]:
        if isinstance(f, S):
            run.append(f)
            continue
        if run:
            out.append(f'<div class="structs">{"".join(fig_html(x, r) for x in run)}</div>' if len(run) > 1 else fig_html(run[0], r))
            run = []
        if f is not None:
            out.append(fig_html(f, r))
    return "".join(out)


# ----------------------------------------------------------------------------- bank questions
def leaf_html(p: P, r, show_d=True):
    mk = f'<span class="mk">[{p.marks}]</span>'
    lor = '<span class="lor" title="Level of response: quality of extended response is assessed">6-mark * extended response</span>' if p.lor else ""
    d = f'<span class="pd">{diff(p.d, False)}</span>' if show_d else ""
    out = f"<div>{mk}{fmt(p.text)}{lor}{d}</div>" + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    if p.unit is not None:
        out += f'<div class="ansline calc"><span></span><span>{fmt(p.alabel or auto_label(p))} ………………………… {fmt(p.unit)}</span></div>'
    elif p.draw:
        out += '<div class="ansline">(draw in the space provided)</div>'
    return out


def parts_html(q: Q, r):
    if len(q.parts) == 1 and not q.parts[0].subs:
        return f'<div class="part"><div class="lab"></div><div>{leaf_html(q.parts[0], r)}</div></div>'
    out = []
    for i, p in enumerate(q.parts):
        L = "abcdefghijklmn"[i]
        if p.subs:
            inner = (f"<div>{fmt(p.text)}</div>" if p.text else "") + figs_html(p.figs, r) + (f"<div>{fmt(p.after)}</div>" if p.after else "")
            for j, s in enumerate(p.subs):
                inner += f'<div class="sub"><div class="lab">({ROMAN[j]})</div><div>{leaf_html(s, r)}</div></div>'
            out.append(f'<div class="part"><div class="lab">({L})</div><div>{inner}</div></div>')
        else:
            out.append(f'<div class="part"><div class="lab">({L})</div><div>{leaf_html(p, r)}</div></div>')
    return "".join(out)


def ms_leaf(label, p: P):
    pts, guide = split_ms(p.ms)
    cells = []
    if p.lor:
        cells.append('<div class="anyn">Level of response – indicative scientific points</div>')
        cells += [f'<div class="pt"><span>•</span><span>{fmt(s)}</span></div>' for s in pts]
        lv = p.levels or LOR_LEVELS
        guide = [f"<b>Level 3 (5–6)</b>: {lv[0]}", f"<b>Level 2 (3–4)</b>: {lv[1]}", f"<b>Level 1 (1–2)</b>: {lv[2]}"] + guide
    else:
        if p.answer:
            cells.append(f'<div class="anyn">Correct answer: {fmt(p.answer)} → {p.marks} mark{"s" if p.marks > 1 else ""}</div>')
        if len(pts) > p.marks and not p.answer:
            cells.append(f'<div class="anyn">Any {p.marks} from:</div>')
        cells += [f'<div class="pt"><span class="tk">✓</span><span>{fmt(s)}</span></div>' for s in pts]
    g = "".join(f"<div>{fmt(x)}</div>" for x in guide)
    return f'<tr><td class="ql">{label}</td><td>{"".join(cells)}</td><td class="mk">{p.marks}</td><td class="guide">{g}</td></tr>'


def ms_html(q: Q):
    rows = []
    if len(q.parts) == 1 and not q.parts[0].subs:
        rows.append(ms_leaf("", q.parts[0]))
    else:
        for i, p in enumerate(q.parts):
            L = "abcdefghijklmn"[i]
            if p.subs:
                for j, s in enumerate(p.subs):
                    rows.append(ms_leaf(f"({L})({ROMAN[j]})", s))
            else:
                rows.append(ms_leaf(f"({L})", p))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th></th><th>Answer (click a point to tick it)</th>'
            f'<th>Marks</th><th>Guidance</th></tr>{"".join(rows)}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td><td></td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    ls = q.leaves()
    if any(l.unit is not None or l.answer for l in ls):
        ty.add("calc")
    if q.lor:
        ty.add("lor")
    if q.p3:
        ty.add("p3")
    return " ".join(sorted(ty))


def question_html(q: Q, label, r, exam_no=None, status=True, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if status else "")
    title = f" – {esc(q.title)}" if q.title else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    lorn = f'<span class="lor">*</span>' if q.lor else ""
    markin = (f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam_no is not None else "")
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span>{lorn} <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{intro}{figs_html(q.figs, r)}{parts_html(q, r)}{ms_html(q)}{markin}</article>')


def mcq_html(m: M, label, r, exam=False, status=True):
    st = ('<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span>' if status and not exam else "")
    stm = ""
    if m.statements:
        stm = '<div class="stmts">' + "".join(f"<div><b>{i + 1}</b><span>{fmt(s)}</span></div>" for i, s in enumerate(m.statements)) + "</div>"
    opts = []
    if m.table_options:
        head = "".join(f"<th>{fmt(h)}</th>" for h in m.table_options)
        rows = "".join(f'<tr><td><button class="opt" data-l="{L}"><b>{L}</b></button></td>' + "".join(f"<td>{fmt(c.strip())}</td>" for c in o.split("|")) + "</tr>"
                       for L, o in zip("ABCD", m.options))
        optsh = f'<table class="optt"><tr><th></th>{head}</tr>{rows}</table>'
    else:
        for L, o in zip("ABCD", m.options):
            if o.startswith("smiles:"):
                rr = figures.render(S(o[7:]))
                inner = f'<img src="{r}fig/{rr["svg"]}" width="{int(rr["w"] * .8)}" alt="structure {L}">'
            else:
                inner = f"<span>{fmt(o)}</span>"
            opts.append(f'<button class="opt" data-l="{L}"><b>{L}</b>{inner}</button>')
        optsh = f'<div class="opts">{"".join(opts)}</div>'
    fb = f'<div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div>'
    after = f"<div>{fmt(m.after)}</div>" if m.after else ""
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">1 mark · {esc(m.id)}</span></div><div class="right">{diff(m.d)}{st}</div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}{stm}{after}{optsh}{fb}</article>')


# ----------------------------------------------------------------------------- real OCR questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    return n if str(n).startswith("http") else f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    p = f"Q{it['q']}" + (letters(it.get("parts") or [it["part"]]) if it["part"] else "")
    return f"{it['label']} · Paper {int(it['paper'])} · {p}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    star = '<span class="lor">*</span>' if it.get("star") else ""
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{r}official/{it["er"]}" target="_blank">Examiners\' report</a>' if it.get("er") else ""
    if it["mcq"]:
        msb = f'<details class="ms"><summary>Answer and explanation</summary><div class="why"><b>{it.get("answer") or "?"}</b>' \
              f'{" – this question was voided by OCR (all candidates were credited)" if it.get("answer") == "void" else ""}{why.past_html(it["id"])}</div></details>'
    elif it.get("ms_img"):
        msb = f'<button class="btn sm showms-btn">Mark scheme</button>'
    else:
        msb = ""
    msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") and not it["mcq"] else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    ids = it.get("ids") or []              # a group of parts: progress is kept per part, and links to one part still land here
    anchors = "".join(f'<span id="{esc(i)}"></span>' for i in ids)
    group = f' data-parts="{" ".join(ids)}"' if ids else ""
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}"{group} data-d="{it["diff"]}" data-ty="past{" mcq" if it["mcq"] else ""}">{anchors}'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span>{star} <span class="meta">{it["marks"]} mark{"s" if it["marks"] != 1 else ""}</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{img}<div class="acts">{msb if not it["mcq"] else ""}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>'
            f'{msimg}{msb if it["mcq"] else ""}</article>')


# ----------------------------------------------------------------------------- pages
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="calc">Calculations</option><option value="lor">6-mark extended</option>'
          '<option value="mcq">Multiple choice</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key terms and definitions</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    for qtext, steps in n.examples:
        out += (f'<div class="worked"><div class="wq"><b>Worked example.</b> {fmt(qtext)}</div><details><summary>Solution</summary><ol>'
                + "".join(f"<li>{fmt(x)}</li>" for x in steps) + "</ol></details></div>")
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


def topic_page(t, qs, ms, past, note, pdfs):
    r = "../"
    pills = '<span class="pill">Module ' + str(t["module"]) + "</span>" + "".join(f'<span class="pill">Paper {p}</span>' for p in t["papers"])
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + ["+".join(it.get("ids") or [it["id"]]) for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    dl = ""
    if pdfs:
        dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(n)}</a>' for n, u in pdfs) +
              f' · <a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:12px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Multiple choice<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real OCR questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq", types=True) + "".join(question_html(q, f"Question {i}", r) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No structured questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"MCQ {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No multiple-choice questions yet.</p>'
    p3 = (filters("tp", types=False) + '<p class="small muted">Every question OCR has set on this topic (June 2017 – June 2025), newest first. '
          'Difficulty is estimated from what the examiners\' report says about how candidates did, together with the demand of the question. '
          'Parts of a question on this topic are shown together as one longer question; parts on other topics are shaded, for context only. '
          f'You need the <a href="{r}official/OCR-H432-DATA-NOV21.pdf" target="_blank">Data Sheet</a> (periodic table, constants, spectroscopy data).</p>'
          + "".join(past_html(it, r) for it in past)) if past else '<p class="muted">OCR has not examined this topic directly in the papers indexed.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def index_page(counts, per_topic):
    hero_ = ('<section class="hero"><div class="wrap"><h1>OCR A Level Chemistry A</h1>'
             '<p>Every topic in the H432 specification with original practice questions and mark schemes, every real OCR question sorted by topic, '
             'and full mock papers built to the exact structure of Papers 1, 2 and 3. Each question carries a 1–5 difficulty rating.</p>'
             f'<span class="pill">{counts["q"]} structured questions</span><span class="pill">{counts["m"]} multiple choice</span>'
             f'<span class="pill">{counts["past"]} real OCR questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else '') + f'<span class="pill">{counts["mocks"]} mock papers</span></div></section>')
    cards = []
    for p, info in PAPERS.items():
        mods = ", ".join(str(m) for m in info["modules"])
        cards.append(f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]} {esc(info["name"])}</h3>'
                     f'<p>{info["marks"]} marks · {info["time"]} · modules {mods}</p><a class="btn sm" href="mocks.html#p{p}">Mock papers</a> '
                     f'<a class="btn ghost sm" href="past.html#p{p}">Past papers</a></div>')
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += ('<div class="note" style="margin-top:16px"><b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) +
             '. Our questions are rated part by part when written; real OCR questions are rated from the examiners\' reports.</div>')
    for mod in MODULES:
        ts = [t for t in TOPICS if t["module"] == mod["n"]]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{mod["n"]}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{t["code"]}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} MCQ · {c["past"]} real OCR'
                        f' <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        body += (f'<div class="modhead mod-{mod["n"]}"><span class="tag">Module {mod["n"]}</span><h2>{esc(mod["name"])}</h2>'
                 f'<span class="pp">{ppills(mod["papers"])}</span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


def past_page(papers_by_series, files):
    hero_ = hero("Real OCR past papers", "Every published H432 A Level paper, June 2017 to June 2025, with mark schemes and examiners' reports. "
                 "Open a paper question by question to see each part's topic and difficulty.")
    order = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21", "NOV20", "JUN19", "JUN18", "JUN17"]
    body = ""
    for p in (1, 2, 3):
        rows = []
        for s in order:
            fs = files.get((f"0{p}", s), {})
            if not fs:
                continue
            lab = {"JUN": "June ", "NOV": "November "}[s[:3]] + "20" + s[3:]
            links = " · ".join(f'<a href="official/{fs[k]}" target="_blank">{n}</a>' for k, n in (("QP", "Question paper"), ("MS", "Mark scheme"), ("ER", "Examiners' report")) if k in fs)
            n = papers_by_series.get((f"0{p}", s), 0)
            rows.append(f'<tr><td><b>{lab}</b></td><td>{links}</td><td><a href="paper/0{p}-{s}.html">By question ({n} questions)</a></td></tr>')
        sam = files.get((f"0{p}", "SAM"), {})
        if sam:
            rows.append(f'<tr><td><b>Sample paper</b></td><td><a href="official/{sam["QP"]}" target="_blank">Sample question paper and mark scheme</a></td><td></td></tr>')
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} {esc(PAPERS[p]["name"])}</h2>'
                 f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>')
    ds = files.get(("DATA", ""), [])
    if ds:
        body += f'<p style="margin-top:20px">You need the <a href="official/{ds}" target="_blank">Data Sheet for Chemistry A</a> for every paper.</p>'
    return page("Past papers", body, 0, "past", hero_)


def paper_page(rec_items, label, paper, series):
    r = "../"
    hero_ = hero(f"{label} · Paper {int(paper)}", f'{PAPERS[int(paper)]["code"]} {esc(PAPERS[int(paper)]["name"])} – question by question, with topic and difficulty for every part.',
                 [(r + "past.html", "Past papers")])
    tot = sum(it["marks"] for it in rec_items)
    body = f'<p class="muted">{len(rec_items)} items · {tot} marks</p>' + filters("pp", False) + '<div id="pp">' + "".join(past_html(it, r) for it in rec_items) + "</div>"
    return page(f"{label} Paper {int(paper)}", body, 1, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", "Full practice papers built to the H432 structure. Papers 1 and 2: 15 multiple-choice questions (15 marks) then 85 marks of "
                 "structured questions with two 6-mark extended responses, 2 h 15 min. Paper 3: 70 marks of synoptic questions across all modules, 1 h 30 min.")
    body = ""
    for p in (1, 2, 3):
        rows = []
        for mk in [m for m in mocks if m["paper"] == p]:
            mods = sorted({BY_SLUG[t]["module"] for t in mk["topics"]})
            rows.append(f'<tr><td><b>Set {mk["n"]:02d}</b></td><td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                        f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                        f'<td>{diff(mk["d"])} <span class="small muted">({mk["dm"]})</span></td><td class="small muted">{mk["marks"]} marks · modules {", ".join(map(str, mods))}</td>'
                        f'<td class="small" data-score="{mk["id"]}"></td></tr>')
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} {esc(PAPERS[p]["name"])}</h2>'
                 f'<table class="list"><tr><th>Set</th><th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def mock_page(mk):
    r = "../"
    p = mk["paper"]
    info = PAPERS[p]
    hero_ = hero(f'Paper {p} · Set {mk["n"]:02d}', f'{info["code"]} {esc(info["name"])} · {info["marks"]} marks · {info["time"]}',
                 [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a> '
           f'<a class="btn ghost sm" href="{r}official/{mk["data_sheet"]}" target="_blank">Data Sheet</a></span></div>')
    body = bar
    n = 1
    if mk["mcqs"]:
        body += '<div class="sechead">SECTION A</div><p class="muted" style="text-align:center">Spend a maximum of 20 minutes on this section. Choose one answer for each question; press <b>Reveal Section A answers</b> when you finish.</p>'
        for m in mk["mcqs"]:
            body += mcq_html(m, f"Question {n}", r, exam=True)
            n += 1
        body += '<p style="text-align:center"><button class="btn" id="revealmcq">Reveal Section A answers</button></p><div class="sechead">SECTION B</div>'
    else:
        body += '<p style="display:none"><button id="revealmcq"></button></p>'
    for q in mk["questions"]:
        body += question_html(q, f"Question {n}", r, exam_no=n, status=False)
        n += 1
    body += '<p class="sechead">END OF QUESTION PAPER</p>'
    return page(f'Paper {p} Set {mk["n"]:02d}', f'<div class="exam" data-id="{mk["id"]}" data-secs="{info["minutes"] * 60}" data-total="{info["marks"]}">{body}</div>',
                1, "mocks", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", 'OCR A Level Chemistry A (H432), version 3.1. <a style="color:#fff" href="official/OCR-H432-SPEC.pdf" target="_blank">Open the full specification (PDF)</a>.')
    body = ('<div class="grid g3">' + "".join(
        f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]}</h3><p>{esc(info["name"])}<br>{info["marks"]} marks · '
        f'{info["time"]}<br>Modules {", ".join(map(str, info["modules"]))}' + ("<br>Section A: 15 multiple choice (15 marks)<br>Section B: 85 marks" if p < 3 else "<br>Structured, synoptic and practical questions") +
        "</p></div>" for p, info in PAPERS.items()) + "</div>")
    body += ('<p class="note" style="margin-top:14px">Assessment objectives across the A level: AO1 knowledge and understanding 31–34%, AO2 application 40–44%, '
             'AO3 analysis and evaluation 25–28%. At least 20% of marks assess Level 2 (or higher) mathematical skills, and at least 15% assess practical skills. '
             'Questions marked * assess the quality of extended response (6 marks, levels of response).</p>')
    for mod in MODULES:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} MCQ · {per_topic[t["slug"]]["past"]} OCR</td></tr>'
                       for t in TOPICS if t["module"] == mod["n"])
        body += (f'<div class="modhead mod-{mod["n"]}"><span class="tag">Module {mod["n"]}</span><h2>{esc(mod["name"])}</h2><span class="pp">{ppills(mod["papers"])}</span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", "One random question at a time from the whole bank – our questions, multiple choice and real OCR questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{t["code"]} {esc(t["name"])}</option>' for t in TOPICS)
    body = (f'<div class="filters"><select id="fpaper"><option value="">All papers</option><option value="1">Paper 1</option><option value="2">Paper 2</option><option value="3">Paper 3</option></select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Multiple choice</option><option value="past">Real OCR questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", "Search every practice question, multiple-choice question and real OCR question by words in the question.")
    body = '<input type="search" id="srch" placeholder="e.g. Born–Haber, buffer, nucleophilic addition, Tollens" style="width:100%;font-size:1.1rem"><div id="res" style="display:grid;gap:8px;margin-top:12px"></div>'
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


def builder_page():
    from . import builder
    hero_ = hero("Build a paper", "Make your own paper from any topics: choose the topics and the total marks, and get Section A of real OCR questions "
                 "and Section B of practice questions, timed and self-marked, ready to print.")
    return page("Build a paper", builder.page_body(esc, diff, DL), 0, "builder", hero_, '<script src="data.js"></script>' + builder.builder_pdf.JSPDF)


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        heads = [h for h, _ in n.sections]
        extra = len(n.examples) if hasattr(n, "examples") else 0
        meta = f'{len(heads)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)
