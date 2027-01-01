"""One crop for each group of question parts shown together (gen/pastidx.py: group, all_groups).

    python tools/group_crops.py     # after tools/past.py --crops, or after topics change -> past/img/, past/nonum/

The parts run on as printed.  Anything before the first part, or between two parts, that is on another topic is
shaded as context.  The mark scheme is the parts' own mark-scheme crops, stacked."""
import os, sys
from collections import defaultdict
from multiprocessing import Pool
import pymupdf
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import past
from gen import pastidx


def stack(ims, path, gap):
    out = Image.new("L", (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), 255)
    y = 0
    for im in ims:
        out.paste(im, (0, y))
        y += im.height + gap
    out.quantize(colors=16).save(path, optimize=True)


def join(regs):
    """Merge regions that run straight on down the same page."""
    out = []
    for pn, a, b in regs:
        if out and out[-1][0] == pn and abs(out[-1][2] - a) < 1:
            out[-1] = (pn, out[-1][1], b)
        else:
            out.append((pn, a, b))
    return out


def blocks(pos, it, doc):
    """[(is_context, regions, label)] down the question; pos = [(page, y, kind, value)]."""
    qi = next(i for i, m in enumerate(pos) if m[2] == "q" and m[3] == it["q"])
    end = next((i for i in range(qi + 1, len(pos)) if pos[i][2] == "q"), len(pos))
    parts = [(pos[i][3], i) for i in range(qi, end) if pos[i][2] == "p"]
    parts = parts[:[p for p, _ in parts].index(it["parts"][-1]) + 1]
    # part (a) runs on from the question's introduction
    starts = [qi] + [i for _, i in parts[1:]]
    out = []
    for (p, i), s in zip(parts, starts):
        regs = past.region_list(pos, s, lambda x, _m=pos[i]: x[2] in ("q", "p") and x != _m, doc)
        ctx = p not in it["parts"]
        if out and out[-1][0] == ctx:
            out[-1][1].extend(regs)
            out[-1][2].append(p)
        else:
            out.append([ctx, regs, [p]])
    return [(c, join(r), ps) for c, r, ps in out]


def one_paper(qp, paper, its):
    path = os.path.join(past.SRC, qp)
    markers = past.parse_qp(path, paper)[1]
    pos = [(m[0], m[1], m[3], m[4]) for m in markers]
    plain, plain_n, ctx, ctx_n = (pymupdf.open(path) for _ in range(4))
    past.blank_numbers(plain_n, markers)
    past.blank_page_turns(plain_n)
    past.mask_answer_space(ctx)
    past.blank_numbers(ctx_n, markers)
    past.mask_answer_space(ctx_n)
    for it in its:
        bl = blocks(pos, it, plain)
        for out, body, shade, qn in ((past.IMG, plain, ctx, f"Question {it['q']}"), (past.NONUM, plain_n, ctx_n, "this question")):
            f = os.path.join(out, it["img"])
            ims = []
            for is_ctx, regs, ps in bl:
                if is_ctx:
                    label = f"Context: {qn} {pastidx.letters(ps).replace('–', ' to ')} - read it, no answer needed"
                    im = past.render_context(shade, regs, None, None, label=label)
                else:
                    past.render(body, regs, f)
                    im = Image.open(f).convert("L")
                if im is not None:
                    ims.append(im)
            stack(ims, f, 16)
            ms = [os.path.join(out, f"{i}-ms.png") for i in it["ids"]]
            stack([Image.open(m).convert("L") for m in ms if os.path.exists(m)], os.path.join(out, it["ms_img"]), 10)
    for d in (plain, plain_n, ctx, ctx_n):
        d.close()


def main():
    by_paper = defaultdict(list)
    for it in pastidx.all_groups(pastidx.build()).values():
        by_paper[it["qp"], it["paper"]].append(it)
    with Pool() as pool:
        pool.starmap(one_paper, [(qp, paper, its) for (qp, paper), its in by_paper.items()])
    print(sum(map(len, by_paper.values())), "groups")


if __name__ == "__main__":
    main()
