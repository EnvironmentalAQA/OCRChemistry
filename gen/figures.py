"""Render question figures once and cache them by content hash.

* S (structures): RDKit -> SVG (site) and PNG (PDF)
* C (graphs) and Sp (IR / NMR / mass spectra): matplotlib -> SVG (site) and PNG (PDF),
  drawn black-on-white in an exam-paper style (graphs on graph paper).
Files go to site/fig/<hash>.svg and build/fig/<hash>.png.
"""
import hashlib, json, os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator, MultipleLocator
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D

from .model import S, C, Sp, Ax, TLC
from . import chem

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_DIR = os.path.join(ROOT, "site", "fig")
PNG_DIR = os.path.join(ROOT, "build", "fig")
plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.linewidth": 0.9, "svg.fonttype": "none",
                     "mathtext.default": "regular"})


def _key(obj):
    return hashlib.md5(json.dumps(obj.__dict__, sort_keys=True, default=str).encode()).hexdigest()[:14]


def _paths(k):
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)
    return os.path.join(SVG_DIR, k + ".svg"), os.path.join(PNG_DIR, k + ".png")


# ----------------------------------------------------------------------------- structures
def _mol(s: S):
    m = Chem.MolFromSmiles(s.smiles)
    if m is None:
        raise ValueError(f"bad SMILES: {s.smiles}")
    if s.explicit:
        m = Chem.AddHs(m)
    AllChem.Compute2DCoords(m)
    return m


def _opts(d, s, k=1):
    o = d.drawOptions()
    o.useBWAtomPalette()
    o.bondLineWidth = 1.5 * k
    o.minFontSize = int(13 * k)
    o.maxFontSize = int(16 * k)
    o.fixedBondLength = 26 * k
    o.padding = 0.08
    o.addStereoAnnotation = False
    o.clearBackground = False
    return o


def _draw(s: S, drawer, k=1):
    m = _mol(s)
    o = _opts(drawer, s, k)
    if s.carbons or s.explicit:
        for a in m.GetAtoms():
            if a.GetSymbol() == "C":
                o.atomLabels[a.GetIdx()] = "C"
            if s.explicit and a.GetSymbol() == "H":
                o.atomLabels[a.GetIdx()] = "H"
    drawer.DrawMolecule(m)
    drawer.FinishDrawing()
    return drawer.GetDrawingText()


def _fit(s: S):
    """Size the canvas to the molecule so small molecules are not shrunk or padded."""
    m = _mol(s)
    conf = m.GetConformer()
    xs = [conf.GetAtomPosition(i).x for i in range(m.GetNumAtoms())]
    ys = [conf.GetAtomPosition(i).y for i in range(m.GetNumAtoms())]
    w = (max(xs) - min(xs)) * 26 / 1.5 + 70
    h = (max(ys) - min(ys)) * 26 / 1.5 + 56
    return int(max(90, min(560, w))), int(max(60, min(380, h)))


def struct(s: S):
    """-> (svg_relative_name, png_path, (w, h))"""
    k = "s" + _key(s)
    svgp, pngp = _paths(k)
    w, h = _fit(s)
    if not os.path.exists(svgp):
        svg = _draw(s, rdMolDraw2D.MolDraw2DSVG(w, h))
        svg = re.sub(r"<\?xml[^>]*>\s*", "", svg)
        svg = re.sub(r"<rect style='opacity:1\.0;fill:#FFFFFF[^>]*>\s*", "", svg)
        open(svgp, "w", encoding="utf-8").write(svg)
    if not os.path.exists(pngp):
        png = _draw(s, rdMolDraw2D.MolDraw2DCairo(w * 3, h * 3), 3)
        open(pngp, "wb").write(png)
    return k + ".svg", pngp, (w, h)


# ----------------------------------------------------------------------------- graphs
def _mt(s):
    """chem markup -> matplotlib mathtext-ish plain label."""
    s = chem._apply(s, lambda x: "$_{" + x + "}$", lambda x: "$^{" + x.replace("–", "-") + "}$")
    return re.sub(r"<[^>]+>", "", s).replace("$$", "")


def _graph_paper(ax):
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.grid(which="major", color="#9a9a9a", linewidth=0.6)
    ax.grid(which="minor", color="#d4d4d4", linewidth=0.35)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)


def _save(fig, k):
    svgp, pngp = _paths(k)
    fig.savefig(svgp, format="svg", bbox_inches="tight", transparent=False, facecolor="white")
    fig.savefig(pngp, format="png", dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return k + ".svg", pngp


def chart(c: C):
    k = "c" + _key(c)
    svgp, pngp = _paths(k)
    if os.path.exists(svgp) and os.path.exists(pngp):
        return k + ".svg", pngp
    fig, ax = plt.subplots(figsize=c.size)
    _graph_paper(ax)
    if c.style == "bars":
        labels = [x for x, _ in next(iter(c.series.values()))]
        for i, (lab, pts) in enumerate(c.series.items()):
            ax.bar([j + i * 0.35 for j in range(len(pts))], [y for _, y in pts], width=0.35 if len(c.series) > 1 else 0.6,
                   color="white", edgecolor="black", hatch=["", "///", "..."][i % 3], label=_mt(lab))
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels([_mt(l) for l in labels])
        ax.grid(which="both", axis="x", visible=False)
    elif not c.blank:
        marks = ["x", "+", "o", "s"]
        for i, (lab, pts) in enumerate(c.series.items()):
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            if c.style == "points":
                ax.plot(xs, ys, linestyle="none", marker=marks[i % 4], color="black", markersize=6, label=_mt(lab))
            elif c.style == "curve":
                import numpy as np
                from scipy.interpolate import make_interp_spline
                if len(xs) > 3:
                    xx = np.linspace(min(xs), max(xs), 200)
                    ax.plot(xx, make_interp_spline(xs, ys, k=3)(xx), color="black", linewidth=1.4, label=_mt(lab))
                else:
                    ax.plot(xs, ys, color="black", linewidth=1.4, label=_mt(lab))
            else:
                ax.plot(xs, ys, color="black", linewidth=1.3, marker=marks[i % 4] if len(xs) < 15 else None, markersize=5,
                        linestyle=["-", "--", ":", "-."][i % 4], label=_mt(lab))
    if c.xlim:
        ax.set_xlim(*c.xlim)
    if c.ylim:
        ax.set_ylim(*c.ylim)
    ax.set_xlabel(_mt(c.x_label))
    ax.set_ylabel(_mt(c.y_label))
    if len(c.series) > 1 and not c.blank:
        ax.legend(frameon=True, fancybox=False, edgecolor="black", fontsize=9)
    return _save(fig, k)


# ----------------------------------------------------------------------------- spectra
def spectrum(sp: Sp):
    import numpy as np
    k = "p" + _key(sp)
    svgp, pngp = _paths(k)
    if os.path.exists(svgp) and os.path.exists(pngp):
        return k + ".svg", pngp
    if sp.kind == "ir":
        fig, ax = plt.subplots(figsize=(6.6, 3.2))
        x = np.linspace(4000, 450, 3000)
        t = np.full_like(x, 96.0)
        rng = np.random.default_rng(len(sp.peaks) * 7 + int(sum(p[0] for p in sp.peaks)))
        # fingerprint-region clutter
        for c0 in rng.uniform(600, 1450, 9):
            t -= rng.uniform(8, 30) / (1 + ((x - c0) / rng.uniform(6, 14)) ** 2)
        for pk in sp.peaks:
            c0, depth, hw = pk[0], pk[1], pk[2] if len(pk) > 2 else 15
            t -= depth * 90 / (1 + ((x - c0) / hw) ** 2)
        t = np.clip(t, 2, 100)
        ax.plot(x, t, color="black", linewidth=1.0)
        ax.set_xlim(4000, 500)
        ax.set_ylim(0, 105)
        ax.set_xlabel("Wavenumber / cm$^{-1}$")
        ax.set_ylabel("Transmittance (%)")
        ax.set_xticks([4000, 3000, 2000, 1500, 1000, 500])
        ax.set_yticks([0, 50, 100])
    elif sp.kind == "ms":
        fig, ax = plt.subplots(figsize=(6.4, 3.0))
        for mz, ab in sp.peaks:
            ax.vlines(mz, 0, ab, color="black", linewidth=1.6)
        top = max(m for m, _ in sp.peaks)
        ax.set_xlim(0, (int(top / 10) + 1) * 10 + 5)
        ax.set_ylim(0, 105)
        ax.xaxis.set_major_locator(MultipleLocator(10))
        ax.xaxis.set_minor_locator(MultipleLocator(5))
        ax.set_xlabel("m/z")
        ax.set_ylabel("Relative intensity (%)")
    else:   # NMR
        fig, ax = plt.subplots(figsize=(6.6, 2.9))
        hi = 220 if sp.kind == "c13" else 12
        x = np.linspace(hi, -0.2, 6000)
        y = np.zeros_like(x)
        J = 0.065 if sp.kind == "h1" else 0
        labels = []
        for pk in sp.peaks:
            if sp.kind == "c13":
                c0, h = pk[0], pk[1] if len(pk) > 1 else 1.0
                y += h / (1 + ((x - c0) / 0.18) ** 2)
            else:
                c0, n, area = pk[0], pk[1], pk[2]
                from math import comb
                lines = [(c0 + (i - (n - 1) / 2) * J, comb(n - 1, i)) for i in range(n)]
                tot = sum(w for _, w in lines)
                for pos, w in lines:
                    y += area * (w / tot) * 1.0 / (1 + ((x - pos) / 0.008) ** 2)
                if len(pk) > 3 and pk[3]:
                    labels.append((c0, pk[3]))
        y = y / y.max() * 100 if y.max() else y
        ax.plot(x, y, color="black", linewidth=0.9)
        if sp.kind == "h1":
            ax.plot([0], [0], alpha=0)
            ax.vlines(0, 0, 18, color="black", linewidth=0.9)   # TMS
            for c0, lab in labels:
                yy = y[(x > c0 - 0.25) & (x < c0 + 0.25)].max()
                ax.text(c0, min(yy, 100) + 6, lab, ha="center", fontsize=9)
        ax.set_xlim(hi, -0.3 if sp.kind == "h1" else -5)
        ax.set_ylim(0, 118)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.xaxis.set_major_locator(MultipleLocator(20 if sp.kind == "c13" else 1))
        ax.set_xlabel("δ / ppm")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if sp.title:
        ax.set_title(sp.title, fontsize=10)
    return _save(fig, k)


def axes(a):
    """Exam-style sketch axes: two arrowed axes, labels, no scale (optionally levels / a curve)."""
    import numpy as np
    k = "a" + _key(a)
    svgp, pngp = _paths(k)
    if os.path.exists(svgp) and os.path.exists(pngp):
        return k + ".svg", pngp
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, markersize=6)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, markersize=6)
    xl, yl = a.x, a.y
    if a.kind == "enthalpy":
        xl, yl = xl or "progress of reaction", yl or "enthalpy"
        if a.levels:
            r, p = a.levels
            yr, yp = (6.0, 3.0) if a.exo else (3.0, 6.0)
            ax.plot([0.6, 3.0], [yr, yr], "k-", lw=1.4)
            ax.plot([7.0, 9.4], [yp, yp], "k-", lw=1.4)
            ax.text(1.8, yr + 0.35, _mt(r), ha="center", fontsize=9)
            ax.text(8.2, yp + 0.35, _mt(p), ha="center", fontsize=9)
    elif a.kind == "boltzmann":
        xl, yl = xl or "energy", yl or "number of molecules"
        if a.curve:
            x = np.linspace(0, 10, 400)
            y = 9.0 * (x / 2.2) ** 1.6 * np.exp(-(x / 2.2) ** 1.25 + 0.2)
            y = y / y.max() * 8.0
            ax.plot(x, y, "k-", lw=1.4)
        if a.ea:
            ax.axvline(6.8, ymax=0.78, color="k", lw=1, ls="--")
            ax.text(6.8, 8.1, "$E_a$", ha="center", fontsize=10)
    ax.set_xlabel(_mt(xl))
    ax.set_ylabel(_mt(yl))
    return _save(fig, k)


def tlc(t):
    """A TLC plate drawn to scale: baseline, solvent front, spots in labelled lanes."""
    from matplotlib.patches import Rectangle, Ellipse
    k = "t" + _key(t)
    svgp, pngp = _paths(k)
    if os.path.exists(svgp) and os.path.exists(pngp):
        return k + ".svg", pngp
    n = len(t.lanes)
    W, H = 2.3 * n + 0.4, t.front + 2.2
    fig, ax = plt.subplots(figsize=(W * 0.55, H * 0.55))
    ax.add_patch(Rectangle((0, 0), W, H, fill=False, lw=1.3))
    base = 1.0
    ax.plot([0, W], [base, base], "k-", lw=0.8)
    ax.plot([0, W], [base + t.front, base + t.front], "k--", lw=0.9)
    ax.text(W + 0.15, base + t.front, "solvent front", va="center", fontsize=8)
    ax.text(W + 0.15, base, "baseline", va="center", fontsize=8)
    for i, (lab, spots) in enumerate(t.lanes):
        x = 1.35 + 2.3 * i
        ax.plot([x], [base], "kx", ms=5)
        for d in spots:
            ax.add_patch(Ellipse((x, base + d), 0.55, 0.38, color="black"))
        ax.text(x, -0.55, _mt(lab), ha="center", va="top", fontsize=8.5)
    ax.set_xlim(-0.2, W + 2.2)
    ax.set_ylim(-1.6, H + 0.2)
    ax.set_aspect("equal")
    ax.axis("off")
    return _save(fig, k)


def render(f):
    """-> dict(svg=name, png=path, w, h) for any figure that is an image (not tables / schemes)."""
    if isinstance(f, S):
        svg, png, (w, h) = struct(f)
        return {"svg": svg, "png": png, "w": w, "h": h}
    if isinstance(f, C):
        svg, png = chart(f)
        return {"svg": svg, "png": png, "w": int(f.size[0] * 96), "h": int(f.size[1] * 96)}
    if isinstance(f, Sp):
        svg, png = spectrum(f)
        return {"svg": svg, "png": png, "w": 640, "h": 300}
    if isinstance(f, Ax):
        svg, png = axes(f)
        return {"svg": svg, "png": png, "w": 430, "h": 290}
    if isinstance(f, TLC):
        svg, png = tlc(f)
        n = len(f.lanes)
        return {"svg": svg, "png": png, "w": int((2.3 * n + 2.6) * 30), "h": int((f.front + 3.8) * 30)}
    raise TypeError(type(f))
