"""Index the real OCR questions (data/past.json from tools/past.py):

* topic(s) for every Section A question and every lettered part of a Section B question,
  scored with the keyword rules in bank/topics.py (only topics the paper can assess),
  with hand overrides in bank/past_overrides.py;
* a 1-5 difficulty rating, estimated from what the examiners' report says about the
  part (e.g. "almost all candidates..." vs "very few candidates...") combined with the
  demand of the part itself (marks, command words, extended response, position).
"""
import json, os, re
from bank.topics import TOPICS, BY_SLUG, PAPERS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "text")

try:
    from bank.past_overrides import OVERRIDES
except ImportError:
    OVERRIDES = {}


def norm(s):
    s = s.lower().replace("–", "-").replace("−", "-").replace("’", "'").replace("∆", "δ")
    return re.sub(r"\s+", " ", s)


def classify(paper, text, stem=""):
    mods = PAPERS[int(paper)]["modules"]
    t, st = norm(text), norm(stem)
    scores = {}
    for tp in TOPICS:
        if tp["module"] not in mods:
            continue
        sc = 0.0
        for pat, w in tp["kw"]:
            n = len(re.findall(pat, t))
            ns = len(re.findall(pat, st))
            sc += w * (min(n, 3) + 0.4 * min(ns, 2))
        if sc:
            scores[tp["slug"]] = sc
    if not scores:
        return [], {}
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    top = ranked[0][1]
    picks = [ranked[0][0]] + [s for s, v in ranked[1:3] if v >= max(4, 0.65 * top)]
    return picks, scores


# ----------------------------------------------------------------------------- examiners' reports
HEAD = re.compile(r"^Question\s+(\d{1,2})\s*((?:\([a-j]\)\s*)?(?:\((?:i|ii|iii|iv|v|vi|vii)\))?)\s*\*?\s*$")


def er_sections(er_name):
    if not er_name:
        return {}
    path = os.path.join(TEXT, er_name[:-4] + ".txt")
    if not os.path.exists(path):      # text/ is gitignored: rebuild it from the report PDF
        src = os.path.join(ROOT, "official-papers", er_name)
        if not os.path.exists(src):
            return {}
        import pymupdf
        os.makedirs(TEXT, exist_ok=True)
        doc = pymupdf.open(src)
        open(path, "w", encoding="utf-8").write("\n".join(f"=== page {i + 1} ===\n" + pg.get_text() for i, pg in enumerate(doc)))
        doc.close()
    lines = open(path, encoding="utf-8").read().split("\n")
    out, key = {}, None
    for ln in lines:
        s = ln.strip()
        if "....." in s:      # contents page
            continue
        m = HEAD.match(s)
        if m:
            parts = re.findall(r"\(([a-z]+)\)", m.group(2) or "")
            letters = [p for p in parts if re.fullmatch(r"[a-h]", p)]
            key = (int(m.group(1)), letters[0] if letters else None)
            out.setdefault(key, "")
            continue
        if key and s and not s.startswith("©") and "Examiners’ report" not in s and not re.match(r"^A Level Chemistry", s):
            out[key] += " " + s
    return out


EASY = [(r"almost all|nearly all|vast majority", 1.4), (r"most candidates (were able|answered|gained|scored|correctly|identified|knew|recalled|could)", 1.0),
        (r"well answered|answered well|well done|handled well|done well|high[- ]scoring|well[- ]known|good attempt|pleasing|confident", 0.9),
        (r"majority of candidates (were able|answered|gained|scored|correctly|identified|knew|recalled|could|chose|selected)", 0.9),
        (r"full marks", 0.4), (r"accessible|straightforward|familiar", 0.8), (r"many candidates (were able|scored|gained|correctly|answered)", 0.6),
        (r"most (candidates )?(chose|selected) the correct", 1.0), (r"\bmost\b", 0.15)]
HARD = [(r"very few|only a few|only a small number|small minority|rarely|seldom", 1.4), (r"challenging|demanding|difficult|struggled|tricky", 1.1),
        (r"few candidates", 0.8), (r"minority of candidates", 0.9), (r"discriminat|differentiat|stretch|a\* ", 1.0), (r"poorly answered|not well answered|less well", 1.1),
        (r"unable to|not able to|failed to|did not (gain|score|realise|recognise|appreciate)", 0.5), (r"common (error|misconception|mistake)", 0.35),
        (r"less than half|under half|half of the candidates|half the candidates", 0.9), (r"many candidates (did not|were unable|failed|lost|confused)", 0.8),
        (r"omitted|no response|left blank", 0.6), (r"incorrect", 0.15)]


def er_score(text):
    t = norm(text)
    if not t.strip():
        return None
    e = sum(w * len(re.findall(p, t)) for p, w in EASY)
    h = sum(w * len(re.findall(p, t)) for p, w in HARD)
    return max(-3.0, min(3.0, h - e))


def demand(item, paper, nq_b, qpos):
    txt = norm(" ".join(s["text"] for s in item["subs"]))
    m = item["marks"]
    d = {1: -0.6, 2: -0.1, 3: 0.25, 4: 0.5}.get(m, 0.8 if m < 6 else 1.0)
    if item["mcq"]:
        d = -0.2
    if item.get("star"):
        d += 0.7
    for pat, w in ((r"\bexplain\b", 0.25), (r"\bsuggest\b", 0.3), (r"\bdeduce\b", 0.45), (r"\bpredict\b", 0.2), (r"\bevaluate|\bcomment\b", 0.3),
                   (r"\bcalculate\b", 0.2), (r"\b(state|name|give|write)\b", -0.25), (r"\bidentify\b", -0.1), (r"unfamiliar|not met|novel", 0.4),
                   (r"\bdetermine\b", 0.25), (r"\bshow (all|your) working|show that", 0.15), (r"\bpropose|\bplan\b|\bdesign\b", 0.35)):
        if re.search(pat, txt):
            d += w
    d += 0.5 * qpos            # later questions in a paper tend to be harder
    return d


LABELS = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
GRADES = {1: "E-D", 2: "C", 3: "B", 4: "A", 5: "A*"}


def build():
    data = json.load(open(os.path.join(ROOT, "data", "past.json"), encoding="utf-8"))
    items = []
    for rec in data:
        paper = rec["paper"]
        er = er_sections(rec.get("er"))
        stems = {l["q"]: l["text"] for l in rec["leaves"] if l["part"] is None}
        qnums = sorted({it["q"] for it in rec["items"] if not it["mcq"]})
        for it in rec["items"]:
            text = " ".join(s["text"] for s in it["subs"])
            stem = stems.get(it["q"], "") if it["part"] else ""
            picks, scores = classify(paper, text, stem)
            if it["id"] in OVERRIDES:
                picks = OVERRIDES[it["id"]]
            if it["mcq"]:
                qpos = (it["q"] - 1) / 14
            else:
                qpos = qnums.index(it["q"]) / max(1, len(qnums) - 1)
            er_txt = er.get((it["q"], it["part"]), "")
            if not er_txt and it["part"] is None:
                er_txt = " ".join(v for (q, p), v in er.items() if q == it["q"])
            es = er_score(er_txt)
            raw = demand(it, paper, len(qnums), qpos) + (0.55 * es if es is not None else 0)
            items.append({**it, "paper": paper, "series": rec["series"], "label": rec["label"], "qp": rec["qp"], "ms": rec["ms"],
                          "er": rec.get("er"), "topics": picks, "raw": raw, "er_text": er_txt.strip()[:1200], "er_used": es is not None,
                          "text": re.sub(r"\s+", " ", text).strip()[:600]})
    # map raw demand onto 1-5 by rank (12 / 23 / 30 / 23 / 12 %)
    order = sorted(range(len(items)), key=lambda i: items[i]["raw"])
    cuts = [0.12, 0.35, 0.65, 0.88]
    for r, i in enumerate(order):
        f = r / max(1, len(order) - 1)
        items[i]["diff"] = 1 + sum(f > c for c in cuts)
    return items


def letters(parts):
    """['a','b','c','e'] -> '(a)–(c), (e)'"""
    runs = []
    for p in parts:
        if runs and ord(p) == ord(runs[-1][-1]) + 1:
            runs[-1].append(p)
        else:
            runs.append([p])
    return ", ".join(f"({r[0]})–({r[-1]})" if len(r) > 2 else ", ".join(f"({p})" for p in r) for r in runs)


def group(items, topic=None):
    """Parts of one question on the same topic become one longer question (crops: tools/group_crops.py).

    With a topic: every part tagged with it (the topic pages).  Without: parts that share their main topic, so each
    part is used once (paper pages, search, quick-fire, paper builder).  Order is kept; 'ids' lists the parts, which
    is what saved progress is stored against."""
    sets = {}
    for it in items:
        key = (it["paper"], it["series"], it["q"], topic or (it["topics"] or [it["id"]])[0]) if it.get("part") else it["id"]
        sets.setdefault(key, []).append(it)
    out = []
    for its in sets.values():
        if len(its) == 1:
            out.append(its[0])
            continue
        its = sorted(its, key=lambda it: it["part"])
        ps = [it["part"] for it in its]
        gid = f"{its[0]['paper']}-{its[0]['series']}-{its[0]['q']}{''.join(ps)}"
        marks = sum(it["marks"] for it in its)
        out.append({**its[0], "id": gid, "ids": [it["id"] for it in its], "parts": ps, "marks": marks,
                    "star": any(it["star"] for it in its), "subs": [s for it in its for s in it["subs"]],
                    "topics": list(dict.fromkeys(t for it in its for t in it["topics"])),
                    "diff": int(sum(it["diff"] * it["marks"] for it in its) / marks + 0.5),
                    "text": " ".join(it["text"] for it in its), "img": f"{gid}.png",
                    "ms_img": f"{gid}-ms.png" if any(it.get("ms_img") for it in its) else None})
    return out


def all_groups(items):
    """Every grouped question the site shows, by id."""
    out = {it["id"]: it for it in group(items) if it.get("ids")}
    for t in {t for it in items for t in it["topics"]}:
        out.update({it["id"]: it for it in group([it for it in items if t in it["topics"]], t) if it.get("ids")})
    return out


if __name__ == "__main__":
    import sys
    from collections import Counter
    sys.stdout.reconfigure(encoding="utf-8")
    its = build()
    c = Counter(t for it in its for t in it["topics"][:1])
    print(len(its), "items;", sum(1 for it in its if not it["topics"]), "unclassified;", sum(it["er_used"] for it in its), "with ER comments")
    for tp in TOPICS:
        print(f"  {tp['code']:6s} {tp['slug']:24s} {c[tp['slug']]:4d}")
    for it in its:
        if not it["topics"]:
            print("  ?", it["id"], it["text"][:110])
