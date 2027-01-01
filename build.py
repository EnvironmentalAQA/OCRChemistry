"""Build the whole site.

    python build.py                 # everything (default 12 mock papers each for Papers 1-2, 10 for Paper 3)
    python build.py --no-pdf        # HTML only (fast)
    python build.py --mocks 20      # more mock papers

Inputs: bank/*.py (QUESTIONS, MCQS), bank/topics.py, data/past.json (tools/past.py),
official-papers/ (tools/fetch_ocr.py), past/img (tools/past.py --crops).
Output: site/  (never edit by hand)."""
import copy
import argparse, importlib, json, os, pkgutil, re, shutil, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import bank
from bank.topics import TOPICS, BY_SLUG, PAPERS
from gen import site, pdf, mocks, pastidx, chem, legacy, why
from gen.model import Q, M, P

SITE = os.path.join(ROOT, "site")
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21", "NOV20", "JUN19", "JUN18", "JUN17"]


def load_bank():
    qs, ms = [], []
    global NOTES
    NOTES = {}
    for m in pkgutil.iter_modules(bank.__path__):
        if m.name in ("topics", "past_overrides", "figures_extra"):
            continue
        mod = importlib.import_module(f"bank.{m.name}")
        qs += getattr(mod, "QUESTIONS", [])
        ms += getattr(mod, "MCQS", [])
        for n in getattr(mod, "NOTES", []):
            if n.topic not in BY_SLUG:
                sys.exit(f"notes: unknown topic {n.topic}")
            if n.topic in NOTES:                      # later notes files extend a topic's notes
                old = NOTES[n.topic]
                old.sections += n.sections
                old.keys += n.keys
                old.mistakes += n.mistakes
                old.examples += n.examples
            else:
                NOTES[n.topic] = copy.deepcopy(n)            # copy: load_bank runs more than once
    from bank.figures_extra import ENHANCE_M
    for m in ms:
        for k, v in ENHANCE_M.get(m.id, {}).items():
            setattr(m, k, list(m.figs) + list(v) if k == "figs" else v)
        extra = " ".join(why.PRACTICE.get(m.id, []))
        if not m.why.endswith(extra):                    # load_bank runs more than once
            m.why += "<br>" + extra
    balance(ms)
    enhance(qs)
    return qs, ms


def enhance(qs):
    """Attach the exam-paper presentation in bank/figures_extra.py (structures, flowcharts, sketch axes)."""
    from bank.figures_extra import ENHANCE
    roman = ["i", "ii", "iii", "iv", "v", "vi", "vii"]
    byid = {q.id: q for q in qs}
    for qid, parts in ENHANCE.items():
        q = byid[qid]
        for path, attrs in parts.items():
            if path == "":
                q.figs = list(q.figs) + list(attrs.get("figs", []))
                if "intro" in attrs:
                    q.intro = attrs["intro"]
                continue
            bits = path.split(".")
            target = q.parts["abcdefghij".index(bits[0])]
            if len(bits) > 1:
                target = target.subs[roman.index(bits[1])]
            for k, v in attrs.items():
                setattr(target, k, list(target.figs) + list(v) if k == "figs" else v)


NUMERIC = re.compile(r"^\s*[–\-+]?\s*[\d.]")


def balance(ms):
    """Spread the correct answers over A–D (deterministically, seeded by question id), as questions
    are written with the answer wherever it falls.  Options that are all numbers keep OCR's ascending
    order; statement questions answered 'Only 1 and 2' are rotated so half become 'Only 2 and 3'."""
    import random
    for m in ms:
        rng = random.Random("ocrchem:" + m.id)
        if m.statements:
            if m.answer == "B" and len(m.statements) == 3 and rng.random() < 0.5:
                s1, s2, s3 = m.statements
                m.statements = [s3, s1, s2]
                m.answer = "C"
            continue
        if all(NUMERIC.match(chem.plain(o)) for o in m.options):
            continue
        right = m.options["ABCD".index(m.answer)]
        opts = list(m.options)
        rng.shuffle(opts)
        m.options = opts
        m.answer = "ABCD"[opts.index(right)]


def validate(qs, ms):
    errs = []
    ids = Counter([q.id for q in qs] + [m.id for m in ms])
    for i, n in ids.items():
        if n > 1:
            errs.append(f"duplicate id {i}")
    for q in qs:
        for t in [q.topic] + q.also:
            if t not in BY_SLUG:
                errs.append(f"{q.id}: unknown topic {t}")
        for k, l in enumerate(q.leaves(), 1):
            if l.marks <= 0:
                errs.append(f"{q.id} leaf {k}: no marks")
            if not l.ms:
                errs.append(f"{q.id} leaf {k}: no mark scheme")
            if l.lor and l.marks != 6:
                errs.append(f"{q.id} leaf {k}: level-of-response parts are 6 marks")
            if not 1 <= l.d <= 5:
                errs.append(f"{q.id} leaf {k}: difficulty {l.d}")
            pts, _ = pdf.split_ms(l.ms)
            if not l.lor and len(pts) < l.marks and not l.answer:
                errs.append(f"{q.id} leaf {k}: {len(pts)} marking points for {l.marks} marks")
        for p in q.parts:
            for s in p.subs:
                if s.subs:
                    errs.append(f"{q.id}: parts nest only two levels deep")
    for m in ms:
        if m.topic not in BY_SLUG:
            errs.append(f"{m.id}: unknown topic {m.topic}")
        if m.answer not in "ABCD" or len(m.answer) != 1:
            errs.append(f"{m.id}: answer {m.answer}")
        if len(m.options) != 4:
            errs.append(f"{m.id}: {len(m.options)} options")
        if not m.why:
            errs.append(f"{m.id}: no explanation")
        if m.id not in why.PRACTICE:
            errs.append(f"{m.id}: not in bank/why/practice_*.txt")
        if len(set(m.options)) != 4:
            errs.append(f"{m.id}: duplicate options")
    if errs:
        print("VALIDATION ERRORS:")
        for e in errs:
            print("  -", e)
        sys.exit(1)


def official_files():
    out = {}
    for n in os.listdir(os.path.join(ROOT, "official-papers")):
        m = re.match(r"OCR-H432-(0[123])-(QP|MS|ER)-([A-Z]{3}\d{2})\.pdf$", n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
        m = re.match(r"OCR-H432-(0[123])-SAM\.pdf$", n)
        if m:
            out.setdefault((m.group(1), "SAM"), {})["QP"] = n
    datas = sorted(n for n in os.listdir(os.path.join(ROOT, "official-papers")) if n.startswith("OCR-H432-DATA"))
    out[("DATA", "")] = "OCR-H432-DATA-NOV21.pdf" if "OCR-H432-DATA-NOV21.pdf" in datas else datas[-1]
    return out


def strip(s):
    return re.sub(r"\s+", " ", chem.plain(s)).strip()


def q_text(q):
    t = [q.intro] + [p.text for p in q.parts] + [s.text for p in q.parts for s in p.subs]
    return strip(" ".join(x for x in t if x))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--mocks", type=int, default=12)
    args = ap.parse_args()

    qs, ms = load_bank()
    validate(qs, ms)
    print(f"Bank: {len(qs)} structured questions ({sum(q.marks for q in qs)} marks), {len(ms)} multiple choice")
    for d in ("topic", "paper", "mock", "pdf/topic", "pdf/mock", "official", "past", "fig"):
        os.makedirs(os.path.join(SITE, d), exist_ok=True)
    with open(os.path.join(SITE, "style.css"), "w", encoding="utf-8") as f:
        from gen.assets import CSS, JS
        f.write(CSS)
    with open(os.path.join(SITE, "app.js"), "w", encoding="utf-8") as f:
        f.write(JS)

    # opt-in auto-mark mode: its script and the Anthropic SDK it loads on demand
    import shutil as _sh; _gd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen")
    os.makedirs(os.path.join(SITE, "vendor"), exist_ok=True)
    _sh.copy2(os.path.join(_gd, "automark.js"), os.path.join(SITE, "automark.js"))
    _sh.copy2(os.path.join(_gd, "vendor", "anthropic-sdk.min.js"), os.path.join(SITE, "vendor", "anthropic-sdk.min.js"))
    # ---- official papers + crops
    files = official_files()
    for n in os.listdir(os.path.join(ROOT, "official-papers")):
        if n.endswith(".pdf"):
            dst = os.path.join(SITE, "official", n)
            if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(os.path.join(ROOT, "official-papers", n)):
                shutil.copy2(os.path.join(ROOT, "official-papers", n), dst)
    src_img = os.path.join(ROOT, "past", "img")
    for n in os.listdir(src_img):
        dst = os.path.join(SITE, "past", n)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(os.path.join(src_img, n)):
            shutil.copy2(os.path.join(src_img, n), dst)
    src_nn = os.path.join(ROOT, "past", "nonum")          # number-masked crops for the paper builder's PDFs
    os.makedirs(os.path.join(SITE, "past", "nonum"), exist_ok=True)
    for n in os.listdir(src_nn):
        dst = os.path.join(SITE, "past", "nonum", n)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(os.path.join(src_nn, n)):
            shutil.copy2(os.path.join(src_nn, n), dst)
    from gen import qimages
    k = qimages.build_all(qs, ms)
    print(f"Question images for the paper builder: {k} re-rendered")

    # ---- real OCR questions
    past = pastidx.build()
    past.sort(key=lambda it: (SERIES_ORDER.index(it["series"]), it["paper"], it["q"], it["part"] or ""))
    past_by_topic = defaultdict(list)
    for it in past:
        for t in it["topics"]:
            past_by_topic[t].append(it)
    for t in past_by_topic:
        past_by_topic[t] = pastidx.group(past_by_topic[t], t)
    grouped = pastidx.group(past)                         # each part once: paper pages, search, quick-fire, paper builder
    lost = [f"{g['id']}: run tools/group_crops.py" for g in pastidx.all_groups(past).values() if not os.path.exists(os.path.join(src_img, g["img"]))]
    if lost:
        sys.exit("missing crops for grouped questions\n" + "\n".join(lost))
    old, old_papers = legacy.build()
    for it in old:
        it.update(mcq=False, part=None, label=it["legacy"])
        for t in it["topics"]:
            past_by_topic[t].append(it)
    print(f"Old-specification questions kept: {len(old)} of {sum(len(p['items']) for p in old_papers)}")
    keep_img = {n for it in old for n in (it.get("img"), it.get("ms_img")) if n}
    for sub in ("", "nonum"):
        for n in os.listdir(os.path.join(SITE, "past", sub)):
            if n.startswith("L-") and n not in keep_img:
                os.remove(os.path.join(SITE, "past", sub, n))
    print(f"Real OCR questions: {len(past)} items shown as {len(grouped)} questions, {sum(1 for it in past if not it['topics'])} unclassified")

    # ---- topic pages + topic PDFs
    by_topic_q, by_topic_m = defaultdict(list), defaultdict(list)
    for q in qs:
        by_topic_q[q.topic].append(q)
    for m in ms:
        by_topic_m[m.topic].append(m)
    per_topic = {}
    for t in TOPICS:
        s = t["slug"]
        tq = sorted(by_topic_q[s], key=lambda q: (q.d, q.id))
        tm = sorted(by_topic_m[s], key=lambda m: (m.d, m.id))
        tp = past_by_topic[s]
        pdfs = []
        if (tq or tm):
            base = os.path.join(SITE, "pdf", "topic", s)
            if not args.no_pdf:
                title = f'{t["code"]} {t["name"]}'
                pdf.build_paper(base + "-QP.pdf", f"Topic questions: {title}", f"H432 topic {t['code']}",
                                f"{len(tm)} multiple-choice and {len(tq)} structured questions · {len(tm) + sum(q.marks for q in tq)} marks",
                                0, len(tm) + sum(q.marks for q in tq), tm, tq, footer=f"Topic {t['code']}")
                pdf.build_ms(base + "-MS.pdf", f"Mark scheme: {title}", "Topic questions", tm, tq, footer=f"Topic {t['code']} mark scheme")
            pdfs = [("Topic questions (PDF)", f"pdf/topic/{s}-QP.pdf"), ("Mark scheme (PDF)", f"pdf/topic/{s}-MS.pdf")]
        with open(os.path.join(SITE, "topic", f"{s}.html"), "w", encoding="utf-8") as f:
            f.write(site.topic_page(t, tq, tm, tp, NOTES.get(s), pdfs))
        if NOTES.get(s):                                   # top-level Notes section
            os.makedirs(os.path.join(SITE, "notes"), exist_ok=True)
            open(os.path.join(SITE, "notes", f"{s}.html"), "w", encoding="utf-8").write(site.notes_topic_page(t, NOTES[s]))
        if t is TOPICS[-1]:
            open(os.path.join(SITE, "notes.html"), "w", encoding="utf-8").write(site.notes_index_page(NOTES))

        per_topic[s] = {"q": len(tq), "m": len(tm), "past": len(tp), "notes": s in NOTES, "ids": [q.id for q in tq] + [m.id for m in tm] + ["+".join(it.get("ids") or [it["id"]]) for it in tp]}
        print(f"  {t['code']:6s} {s:24s} {len(tq):3d} Q  {len(tm):3d} MCQ  {len(tp):3d} OCR")

    # ---- mock papers
    used = Counter()
    mk_all = []
    for p in (1, 2, 3):
        n_sets = args.mocks if p < 3 else max(1, args.mocks - 2)
        for n in range(1, n_sets + 1):
            mk = mocks.assemble(p, n, qs, ms, used)
            if mk["marks"] != PAPERS[p]["marks"] or not mk["questions"]:
                print(f"  ! Paper {p} set {n}: {mk['marks']} marks - bank cannot fill this paper yet")
                continue
            mk["data_sheet"] = files[("DATA", "")]
            mk_all.append(mk)
            base = os.path.join(SITE, "pdf", "mock", mk["id"])
            info = PAPERS[p]
            if not args.no_pdf:
                pdf.build_paper(base + "-QP.pdf", f"Paper {p}: {info['name']}", info["code"], f"Practice paper set {n:02d}",
                                info["minutes"], info["marks"], mk["mcqs"], mk["questions"], footer=f"{info['code']} practice set {n:02d}")
                pdf.build_ms(base + "-MS.pdf", f"Mark scheme – Paper {p} practice set {n:02d}", f"{info['code']} {info['name']} · {info['marks']} marks",
                             mk["mcqs"], mk["questions"], footer=f"{info['code']} practice set {n:02d} mark scheme")
            with open(os.path.join(SITE, "mock", mk["id"] + ".html"), "w", encoding="utf-8") as f:
                f.write(site.mock_page(mk))
        print(f"  Paper {p}: {len([m for m in mk_all if m['paper'] == p])} mock papers")

    # ---- real papers by question
    counts_series = Counter()
    groups = defaultdict(list)
    for it in grouped:
        groups[(it["paper"], it["series"])].append(it)
    for (p, s), its in groups.items():
        its.sort(key=lambda it: (it["q"], it["part"] or ""))
        counts_series[(p, s)] = len(its)
        with open(os.path.join(SITE, "paper", f"{p}-{s}.html"), "w", encoding="utf-8") as f:
            f.write(site.paper_page(its, its[0]["label"], p, s))

    # ---- quick-fire / search data
    items = []
    for q in qs:
        papers = [p for p in (1, 2, 3) if mocks.eligible(q, p) or (p == 3)] if not q.p3 else [3]
        items.append({"id": q.id, "k": "q", "p": papers, "t": [q.topic] + q.also, "d": q.d, "n": f"{BY_SLUG[q.topic]['code']} {q.title or BY_SLUG[q.topic]['name']} ({q.marks} marks)",
                      "u": f"topic/{q.topic}.html#{q.id}", "s": q_text(q).lower(), "h": site.question_html(q, "Question", ""), "mk": q.marks, "lor": q.lor,
                      "img": f"qimg/{q.id}.png", "msi": f"qimg/{q.id}-ms.png", "star": 1 if (len(q.parts) == 1 and q.parts[0].lor and not q.parts[0].subs) else 0})
    for m in ms:
        mod = BY_SLUG[m.topic]["module"]
        items.append({"id": m.id, "k": "m", "p": [p for p in (1, 2, 3) if mod in PAPERS[p]["modules"]], "t": [m.topic], "d": m.d,
                      "n": f"{BY_SLUG[m.topic]['code']} multiple choice", "u": f"topic/{m.topic}.html#{m.id}",
                      "s": strip(m.stem + " " + " ".join(m.statements) + " " + " ".join(o for o in m.options if not o.startswith("smiles:"))).lower(),
                      "h": site.mcq_html(m, "Multiple choice", ""), "mk": 1, "img": f"qimg/{m.id}.png", "ans": m.answer})
    for it in grouped:
        items.append({"id": it["id"], **({"ids": it["ids"]} if it.get("ids") else {}), "k": "past", "p": [int(it["paper"])], "t": it["topics"], "d": it["diff"], "n": site.past_label(it),
                      "u": f"paper/{it['paper']}-{it['series']}.html#{it['id']}", "s": it["text"].lower()[:500 * len(it.get("ids") or [1])], "h": site.past_html(it, ""),
                      "mk": it["marks"], "mcq": it["mcq"], "sr": it["series"], "q": it["q"], "pt": it["part"] or "", "lor": 1 if it.get("star") else 0,
                      "img": f"past/nonum/{it['img']}" if it.get("img") else "", "msi": f"past/nonum/{it['ms_img']}" if it.get("ms_img") else "",
                      "ans": it.get("answer") or "", "star": 1 if (it.get("star") and not it["part"]) else 0})
    for it in old:
        items.append({"id": it["id"], "k": "past", "o": 1, "p": it["papers"] or [1], "t": it["topics"], "d": it["diff"], "n": site.past_label(it),
                      "u": f"{legacy.page_name(it)}#{it['id']}", "s": it["text"].lower()[:500], "h": site.past_html(it, ""),
                      "mk": it["marks"], "mcq": False, "sr": it["series"], "q": it["q"], "pt": "", "lor": 0,
                      "img": f"past/nonum/{it['img']}" if it.get("img") else "", "msi": f"past/{it['ms_img']}" if it.get("ms_img") else "",
                      "ans": "", "star": 0})
    with open(os.path.join(SITE, "data.js"), "w", encoding="utf-8") as f:
        f.write(site.data_js(items))

    # ---- top-level pages
    counts = {"q": len(qs), "m": len(ms), "past": len(grouped), "old": len(old), "mocks": len(mk_all)}
    pages = {"index.html": site.index_page(counts, per_topic), "past.html": site.past_page(counts_series, files),
             "mocks.html": site.mocks_page(mk_all), "spec.html": site.spec_page(per_topic),
             "practice.html": site.practice_page(), "search.html": site.search_page(), "builder.html": site.builder_page()}
    pages["past.html"] = legacy.inject(pages["past.html"], legacy.past_section(old_papers))
    os.makedirs(os.path.join(SITE, "old"), exist_ok=True)
    for p in old_papers:
        open(os.path.join(SITE, legacy.page_name(p)), "w", encoding="utf-8").write(legacy.paper_page(site, p))
    for name, html in pages.items():
        with open(os.path.join(SITE, name), "w", encoding="utf-8") as f:
            f.write(html)
    print(f"Done -> {os.path.join(SITE, 'index.html')}")


if __name__ == "__main__":
    main()
    # A* deep dives (deep/*.py) are injected into the built notes and topic pages last
    import runpy
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "deepdive.py"), run_name="__main__")
