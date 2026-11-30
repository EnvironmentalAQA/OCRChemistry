"""Assemble mock papers to the H432 structure.

Paper 1 / Paper 2 (100 marks): Section A = 15 multiple-choice questions from the paper's modules,
spread over the modules roughly as OCR does; Section B = exactly 85 marks of structured questions,
6-8 questions, exactly two 6-mark level-of-response parts, no topic twice, every content module of
the paper represented.  Paper 3 (70 marks): 5-6 synoptic questions written for Unified chemistry,
exactly 70 marks, at least one 6-mark extended response.
Reuse across sets is spread evenly (least-used questions first) and every set is reproducible."""
import random
from collections import Counter
from dataclasses import replace
from gen.model import Q
from bank.topics import BY_SLUG, PAPERS

MCQ_SPREAD = {1: {1: 1, 2: 4, 3: 5, 5: 5}, 2: {1: 1, 2: 3, 4: 6, 6: 5}}
B_MARKS = {1: 85, 2: 85, 3: 70}
B_COUNT = {1: (6, 9), 2: (6, 9), 3: (5, 6)}
CORE_MODS = {1: (3, 5), 2: (4, 6), 3: ()}


def q_modules(q):
    return {BY_SLUG[t]["module"] for t in [q.topic] + list(q.also)}


def eligible(q, paper):
    if paper == 3:
        return q.p3 or q.marks >= 10 or (q.lor and len(q.leaves()) == 1)
    if q.p3:
        return False
    return q_modules(q) <= set(PAPERS[paper]["modules"])


def pick_mcqs(paper, rng, mcqs, used):
    mods = set(PAPERS[paper]["modules"])
    pool = [m for m in mcqs if BY_SLUG[m.topic]["module"] in mods]
    chosen, per_topic = [], Counter()
    for mod, n in MCQ_SPREAD[paper].items():
        cands = [m for m in pool if BY_SLUG[m.topic]["module"] == mod and m not in chosen]
        rng.shuffle(cands)
        cands.sort(key=lambda m: used[m.id])
        for m in cands:
            if len([c for c in chosen if BY_SLUG[c.topic]["module"] == mod]) >= n:
                break
            if per_topic[m.topic] >= 2:
                continue
            chosen.append(m)
            per_topic[m.topic] += 1
    rest = [m for m in pool if m not in chosen]
    rng.shuffle(rest)
    rest.sort(key=lambda m: used[m.id])
    for m in rest:
        if len(chosen) >= 15:
            break
        if per_topic[m.topic] < 2:
            chosen.append(m)
            per_topic[m.topic] += 1
    for m in rest:
        if len(chosen) >= 15:
            break
        if m not in chosen:
            chosen.append(m)
    chosen = chosen[:15]
    chosen.sort(key=lambda m: (tuple(int(x) for x in BY_SLUG[m.topic]["code"].split(".")), m.id))
    return chosen


def section(q):
    """'3.1', '5.2' ... the spec section a question belongs to."""
    return ".".join(BY_SLUG[q.topic]["code"].split(".")[:2])


def merge(qa, qb):
    """Combine two related bank questions into one themed OCR-style question
    ('This question is about ...').  Each source question's stem and figures move into its first part."""
    parts = []
    for q in (qa, qb):
        ps = list(q.parts)
        if q.intro or q.figs:
            f = ps[0]
            lead = q.intro
            after = "<br>".join(x for x in (f.text, f.after) if x)
            ps[0] = replace(f, text=lead, figs=list(q.figs) + list(f.figs), after=after)
        parts += ps
    names = []
    for t in [qa.topic, qb.topic]:
        n = BY_SLUG[t]["name"].split(" (")[0]
        n = n[0].lower() + n[1:] if not n[:2].isupper() else n
        if n not in names:
            names.append(n)
    intro = "This question is about " + " and ".join(names) + "."
    also = sorted({qb.topic, *qa.also, *qb.also} - {qa.topic})
    return Q(id=f"{qa.id}+{qb.id}", topic=qa.topic, parts=parts, intro=intro, also=also,
             title=f"{qa.title} / {qb.title}", p3=qa.p3 and qb.p3)


def units(paper, questions):
    """Candidate Section B questions: single bank questions and merged same-section pairs."""
    pool = [q for q in questions if eligible(q, paper)]
    singles = [q for q in pool if q.marks >= 9 or (q.lor and len(q.leaves()) == 1)]
    pairs = []
    lim = 22 if paper < 3 else 24
    for i, a in enumerate(pool):
        if a.lor and len(a.leaves()) == 1:
            continue
        for b in pool[i + 1:]:
            if b.lor and len(b.leaves()) == 1:
                continue
            if section(a) == section(b) and 11 <= a.marks + b.marks <= lim and a.lor + b.lor <= 1 and len(a.parts) + len(b.parts) <= 8:
                pairs.append((a, b))
    out = [{"base": (q,), "marks": q.marks, "lor": q.lor, "topics": {q.topic}, "mods": q_modules(q)} for q in singles]
    out += [{"base": (a, b), "marks": a.marks + b.marks, "lor": a.lor + b.lor, "topics": {a.topic, b.topic}, "mods": q_modules(a) | q_modules(b)} for a, b in pairs]
    return out


def pick_section_b(paper, rng, questions, used, tries=5000):
    cand_all = units(paper, questions)
    target, (kmin, kmax) = B_MARKS[paper], B_COUNT[paper]
    best = None
    for attempt in range(tries):
        k = rng.randint(kmin, kmax)
        cands = cand_all[:]
        rng.shuffle(cands)
        cands.sort(key=lambda u: sum(used[q.id] for q in u["base"]) / len(u["base"]) + rng.random() * 1.2)
        chosen, topics, ids, lor, marks = [], set(), set(), 0, 0
        for u in cands:
            if len(chosen) == k - 1:
                break
            if u["topics"] & topics or ids & {q.id for q in u["base"]} or marks + u["marks"] > target - 6:
                continue
            if lor + u["lor"] > 2:
                continue
            chosen.append(u)
            topics |= u["topics"]
            ids |= {q.id for q in u["base"]}
            lor += u["lor"]
            marks += u["marks"]
        if len(chosen) != k - 1:
            continue
        need = target - marks
        lasts = [u for u in cands if u["marks"] == need and not (u["topics"] & topics) and not (ids & {q.id for q in u["base"]})]
        if paper < 3:
            lasts = [u for u in lasts if lor + u["lor"] == 2]
        else:
            lasts = [u for u in lasts if 1 <= lor + u["lor"] <= 2]
        for last in lasts:
            sel = chosen + [last]
            mods = set().union(*(u["mods"] for u in sel))
            if not all(m in mods for m in CORE_MODS[paper]):
                continue
            if paper == 3 and (len(mods) < 4 or sum(1 for u in sel if u["base"][0].p3) < 3):
                continue
            if paper < 3:
                core = Counter(m for u in sel for m in u["mods"] if m in CORE_MODS[paper])
                if any(core[m] < 2 for m in CORE_MODS[paper]):
                    continue
            score = sum(used[q.id] for u in sel for q in u["base"]) + 0.3 * sum(len(u["base"]) - 1 for u in sel)
            if best is None or score < best[0]:
                best = (score, sel)
        if best and best[0] < 0.7:
            break
    if not best:
        return [], []
    sel = best[1]
    key = lambda u: (u["lor"] > 0 and u["marks"] == 6, tuple(int(x) for x in BY_SLUG[u["base"][0].topic]["code"].split(".")), u["base"][0].id)
    sel.sort(key=key)
    qs = [u["base"][0] if len(u["base"]) == 1 else merge(*u["base"]) for u in sel]
    base = [q for u in sel for q in u["base"]]
    return qs, base


def assemble(paper, n, questions, mcqs, used, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    ms = pick_mcqs(paper, rng, mcqs, used) if paper < 3 else []
    qs, base = pick_section_b(paper, rng, questions, used)
    for x in ms + base:
        used[x.id] += 1
    marks = len(ms) + sum(q.marks for q in qs)
    items = [(m.d, 1) for m in ms] + [(q.d, q.marks) for q in qs]
    dm = sum(a * b for a, b in items) / max(1, sum(b for _, b in items))
    d = round(dm)
    topics = sorted({m.topic for m in ms} | {t for q in qs for t in [q.topic] + q.also})
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "mcqs": ms, "questions": qs, "marks": marks, "d": max(1, min(5, d)), "dm": round(dm, 1), "topics": topics}
