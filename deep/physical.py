"""A* deep dives: physical chemistry (OCR Chemistry A H432): Boltzmann, Born–Haber, pH curves."""
import math
from _svg import *

# ---------------------------------------------------------------- Boltzmann distribution
X0, Y0, X1, Y1 = 90, 330, 760, 50


def _mb(T, peak_scale=1.0):
    pts = []
    for i in range(0, 201):
        E = i / 200 * 10
        f = (E ** 1.0) * math.exp(-E / T) / T ** 2
        pts.append((X0 + E / 10 * (X1 - X0), Y0 - f * 680 * peak_scale))
    return pts


def _area(pts, xmin):
    sel = [(x, y) for x, y in pts if x >= xmin]
    return "M" + f"{sel[0][0]:.1f},{Y0} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in sel) + f" L{sel[-1][0]:.1f},{Y0} Z"


T1, T2 = _mb(1.2), _mb(1.7)
EA, ECAT = X0 + 5.4 / 10 * (X1 - X0), X0 + 3.4 / 10 * (X1 - X0)
BOLTZ = svg(820, 380,
    axes(X0, Y0, X1, Y1, "energy", "number of molecules"),
    path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in T1), "blue", 3),
    g(path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in T2), "red", 3), text(440, 292, "higher T", 13, "start", weight="700", fill=C["red"]), s=3),
    g(line(EA, Y0, EA, 70, "ink", 2, arrow=False, dash="6 4"), text(EA, 60, "Eₐ", 16, weight="700")),
    g(path(_area(T1, EA), "blue", 0, fill="#3b82f6", fill_opacity=".35"), only="2"),
    g(path(_area(T2, EA), "red", 0, fill="#e03131", fill_opacity=".3"), path(_area(T1, EA), "blue", 0, fill="#3b82f6", fill_opacity=".45"), only="3"),
    g(line(ECAT, Y0, ECAT, 90, "green", 2, arrow=False, dash="6 4"), text(ECAT, 80, "Eₐ (catalyst)", 13, weight="700", fill=C["green"]),
      path(_area(T1, ECAT), "green", 0, fill="#22a06b", fill_opacity=".3"), only="4"),
    text(185, 70, "most molecules have|moderate energy", 12, cls="mu"),
)
BOLTZ_CAPS = [
    "The <b>Boltzmann distribution</b> shows how molecular energies are spread in a gas. It starts at the origin (no molecule has zero energy) and never touches the energy axis at high energy.",
    "Only molecules with <b>energy ≥ Eₐ</b> (shaded) can react when they collide.",
    "At a <b>higher temperature</b> the peak moves right and lower; the <b>area under the curve stays the same</b> (same number of molecules). Many more molecules now exceed Eₐ, so there are more <b>successful collisions per second</b>.",
    "A <b>catalyst</b> provides an alternative route with a <b>lower activation energy</b>. The curve is unchanged, but a bigger area lies beyond the new Eₐ.",
]

# ---------------------------------------------------------------- Born–Haber cycle (NaCl)
def by(E):
    return 300 - E * 0.33


LV = [(0, "Na(s) + ½Cl₂(g)", 120), (107, "Na(g) + ½Cl₂(g)", 120), (229, "Na(g) + Cl(g)", 120),
      (725, "Na⁺(g) + e⁻ + Cl(g)", 120), (376, "Na⁺(g) + Cl⁻(g)", 420), (-411, "NaCl(s)", 120)]


def _lvl(E, lab, x, s):
    return g(line(x, by(E), x + 200, by(E), "ink", 3, arrow=False), text(x + 210, by(E), lab, 13, "start", weight="600"), s=s)


BH = svg(820, 470,
    _lvl(0, LV[0][1], 120, 1),
    _lvl(107, LV[1][1], 120, 1), g(line(160, by(0), 160, by(107) + 3, "red"), text(150, by(53), "+107 atomisation Na", 12, "end", fill=C["red"], weight="700"), s=1),
    _lvl(229, LV[2][1], 120, 2), g(line(160, by(107), 160, by(229) + 3, "red"), text(150, by(168), "+122 atomisation Cl", 12, "end", fill=C["red"], weight="700"), s=2),
    _lvl(725, LV[3][1], 120, 3), g(line(160, by(229), 160, by(725) + 3, "red"), text(150, by(477), "+496 1st IE Na", 12, "end", fill=C["red"], weight="700"), s=3),
    _lvl(376, LV[4][1], 420, 4), g(line(470, by(725), 470, by(376) - 3, "blue"), text(480, by(550), "−349 1st electron affinity Cl", 12, "start", fill=C["blue"], weight="700"), s=4),
    _lvl(-411, LV[5][1], 120, 5), g(line(190, by(0), 190, by(-411) - 3, "blue"), text(200, by(-200), "−411 ΔfH", 12, "start", fill=C["blue"], weight="700"), s=5),
    g(line(520, by(376), 520, by(-411) - 3, "green", 3), text(530, by(-20), "lattice enthalpy", 14, "start", fill=C["green"], weight="700"),
      text(530, by(-75), "= −411 − (107 + 122 + 496 − 349)", 13, "start", fill=C["green"]),
      text(530, by(-130), "= −787 kJ mol⁻¹", 15, "start", fill=C["green"], weight="700"), s=6),
)
BH_CAPS = [
    "Start from the elements in their standard states. <b>Atomise sodium</b>: Na(s) → Na(g), ΔatH = +107 kJ mol⁻¹ (endothermic: bonds broken).",
    "<b>Atomise chlorine</b>: ½Cl₂(g) → Cl(g), +122 kJ mol⁻¹. Note it is per mole of <b>atoms formed</b>, so it is half the Cl–Cl bond enthalpy.",
    "<b>First ionisation energy</b> of sodium: Na(g) → Na⁺(g) + e⁻, +496 kJ mol⁻¹.",
    "<b>First electron affinity</b> of chlorine: Cl(g) + e⁻ → Cl⁻(g), −349 kJ mol⁻¹ (exothermic: the electron is attracted to the nucleus).",
    "The <b>enthalpy of formation</b> links the elements directly to NaCl(s): −411 kJ mol⁻¹.",
    "By Hess's law, the two routes from the gaseous ions are equal. <b>Lattice enthalpy</b> (gaseous ions → solid lattice) = −411 − (+376) = <b>−787 kJ mol⁻¹</b>.",
]

# ---------------------------------------------------------------- titration curve: weak acid + strong base
def _ph_weak(v, Ka=1.7e-5, ca=0.1, va=25.0, cb=0.1):
    """Exact pH from the charge balance [H+] + [Na+] = [A-] + [OH-] (solved by bisection on log[H+])."""
    vt = (va + v) / 1000
    ct, na = ca * va / 1000 / vt, cb * v / 1000 / vt
    lo, hi = -14.5, 0.5
    for _ in range(80):
        mid = (lo + hi) / 2
        h = 10 ** mid
        f = h + na - ct * Ka / (Ka + h) - 1e-14 / h
        lo, hi = (lo, mid) if f > 0 else (mid, hi)
    return -(lo + hi) / 2


def _ph_strong(v, ca=0.1, va=25.0, cb=0.1):
    na, nb = ca * va / 1000, cb * v / 1000
    vt = (va + v) / 1000
    if nb < na - 1e-9:
        return -math.log10((na - nb) / vt)
    if abs(nb - na) < 1e-9:
        return 7.0
    return 14 + math.log10((nb - na) / vt)


def gx(v):
    return 90 + v / 50 * 660


def gy(ph):
    return 340 - ph / 14 * 290


def _curve(fn):
    vs = [i / 10 for i in range(0, 501) if abs(i / 10 - 25) > 0.05] + [25.0]
    vs.sort()
    return "M" + " L".join(f"{gx(v):.1f},{gy(fn(v)):.1f}" for v in vs)


TIT = svg(820, 400,
    axes(90, 340, 750, 50, "volume of 0.100 mol dm⁻³ NaOH added / cm³", "pH",
         [(gx(v), str(v)) for v in range(0, 51, 10)], [(gy(p), str(p)) for p in range(0, 15, 2)]),
    path(_curve(_ph_strong), "grey", 2, dash="6 5"),
    path(_curve(_ph_weak), "blue", 3.5),
    line(gx(12.5), gy(0), gx(12.5), gy(4.77), "purple", 1.5, arrow=False, dash="3 3"),
    line(90, gy(4.77), gx(12.5), gy(4.77), "purple", 1.5, arrow=False, dash="3 3"),
    circle(gx(12.5), gy(4.77), 6, "purple", fo=1),
    text(gx(12.5) + 10, gy(4.77) + 22, "half-neutralisation: pH = pKₐ = 4.77", 12, "start", weight="700", fill=C["purple"]),
    '<rect x="%.0f" y="%.0f" width="40" height="%.0f" fill="#22a06b" fill-opacity=".22"/>' % (gx(25) - 20, gy(10.0), gy(8.2) - gy(10.0)),
    text(gx(25) + 26, gy(9.1), "phenolphthalein range (8.2–10)", 12, "start", weight="700", fill=C["green"]),
    text(gx(42), gy(4.0), "strong acid (HCl), dashed", 12, fill=C["grey"]),
    text(gx(6), gy(6.9), "buffer region", 12, weight="700", fill=C["blue"]),
)

DEEP = [
    dict(topic="rates", title="Boltzmann distributions: temperature vs catalyst",
         intro="Six-mark rate questions reward a <b>labelled sketch</b> plus the words <b>activation energy</b>, <b>proportion of molecules</b> and <b>successful collisions per unit time</b>.",
         blocks=[
             ("anim", "Boltzmann distribution", BOLTZ, BOLTZ_CAPS),
             ("model", "Using the Boltzmann distribution, explain why a small increase in temperature greatly increases the rate of reaction.", 4, [
                 "At higher temperature the distribution shifts to higher energy (peak lower and to the right; same area).",
                 "A much greater proportion of molecules have energy ≥ Eₐ.",
                 "Molecules also move faster, so collide more often, but this is a minor effect.",
                 "So there are more successful collisions per unit time, increasing the rate.",
             ], "Sketch and words together: the examiner wants both the curve change and the link to collisions that exceed Eₐ."),
             ("pitfalls", [
                 "Drawing the high-temperature curve taller, or making it cross the x-axis.",
                 "Saying a catalyst “gives molecules more energy” or shifts the curve.",
                 "Writing “more collisions” without “successful” and “per second”.",
             ]),
             ("check", [
                 ("Why does the curve start at the origin?", "No molecules have zero energy."),
                 ("What happens to the area under the curve when temperature rises?", "It stays the same, because the number of molecules is unchanged."),
             ]),
         ]),
    dict(topic="lattice-enthalpy", title="Born–Haber cycles step by step",
         intro="Build the cycle one arrow at a time. Upward arrows are endothermic, downward are exothermic, and the lattice enthalpy closes the loop.",
         blocks=[
             ("anim", "Born–Haber cycle for sodium chloride", BH, BH_CAPS),
             ("table", ["Factor", "Effect on lattice enthalpy", "Reason"], [
                 ["Smaller ionic radius", "More exothermic (more negative)", "Ions closer together: stronger electrostatic attraction"],
                 ["Greater ionic charge", "More exothermic", "Stronger attraction between ions of higher charge"],
             ]),
             ("tip", "For MgCl₂ you need <b>two</b> ionisation energies (1st + 2nd), <b>2 ×</b> atomisation of Cl and <b>2 ×</b> electron affinity of Cl. For an oxide, the <b>second electron affinity</b> of O is endothermic (adding an electron to a negative ion is repelled)."),
             ("model", "Explain why the lattice enthalpy of MgO is more exothermic than that of NaCl.", 3, [
                 "Mg²⁺ and O²⁻ have greater charges than Na⁺ and Cl⁻.",
                 "Mg²⁺ is smaller than Na⁺ and O²⁻ is smaller than Cl⁻, so ions are closer.",
                 "So there is stronger electrostatic attraction between the ions in MgO.",
             ]),
             ("pitfalls", [
                 "Using the Cl–Cl bond enthalpy instead of half of it.",
                 "Getting the sign of lattice enthalpy wrong (formation of a lattice from gaseous ions is exothermic).",
                 "Saying “stronger ionic bonds” without “attraction between oppositely charged ions”.",
             ]),
             ("check", [
                 ("Write the equation that represents the lattice enthalpy of CaCl₂.", "Ca²⁺(g) + 2Cl⁻(g) → CaCl₂(s)."),
                 ("ΔsolH = −ΔLEH + ΣΔhydH. Why does hydration enthalpy become more exothermic for smaller ions?", "Smaller ions (or higher charge) have a greater charge density, so attract water molecules more strongly."),
             ]),
         ]),
    dict(topic="acids-buffers", title="Reading a pH titration curve",
         intro="The curve is a data source. A* answers <b>read pKₐ from half-neutralisation</b>, explain the <b>buffer region</b> and <b>choose an indicator</b> from the vertical section.",
         blocks=[
             ("fig", TIT, "25.0 cm³ of 0.100 mol dm⁻³ ethanoic acid titrated with 0.100 mol dm⁻³ NaOH (calculated curve, Kₐ = 1.7 × 10⁻⁵). The dashed curve is a strong acid for comparison."),
             ("steps", [
                 ("Start", "Weak acid only: [H⁺] = √(Kₐ × [HA]) = √(1.7×10⁻⁵ × 0.100) = 1.30×10⁻³; pH = 2.89."),
                 ("Buffer region", "HA and A⁻ both present: [H⁺] = Kₐ × [HA]/[A⁻]. Adding OH⁻ removes some HA but pH changes slowly."),
                 ("Half-neutralisation", "[HA] = [A⁻], so [H⁺] = Kₐ and <b>pH = pKₐ</b> (4.77). This is how Kₐ is found experimentally."),
                 ("Equivalence (25.0 cm³)", "Only CH₃COO⁻: a weak base, so pH is above 7 (about 8.7). The vertical section is roughly pH 7–11."),
                 ("Indicator", "Choose one whose <b>pH range lies within the vertical section</b>: phenolphthalein (8.2–10), not methyl orange (3.1–4.4)."),
             ]),
             ("h", "How a buffer works"),
             ("table", ["Add", "What happens", "Equilibrium CH₃COOH ⇌ H⁺ + CH₃COO⁻"], [
                 ["Small amount of acid (H⁺)", "H⁺ reacts with the large reservoir of CH₃COO⁻", "Shifts left; [H⁺] barely changes"],
                 ["Small amount of alkali (OH⁻)", "OH⁻ reacts with H⁺ (H⁺ + OH⁻ → H₂O); CH₃COOH dissociates to replace H⁺", "Shifts right; [H⁺] barely changes"],
             ]),
             ("model", "A buffer contains 0.200 mol dm⁻³ CH₃COOH and 0.100 mol dm⁻³ CH₃COONa. Kₐ = 1.7 × 10⁻⁵ mol dm⁻³. Calculate its pH.", 2, [
                 "[H⁺] = Kₐ × [HA]/[A⁻] = 1.7×10⁻⁵ × 0.200/0.100 = 3.4×10⁻⁵ mol dm⁻³.",
                 "pH = −log(3.4×10⁻⁵) = 4.47.",
             ]),
             ("pitfalls", [
                 "Saying a buffer keeps the pH “constant”. It <b>minimises</b> pH change for small additions.",
                 "Using the weak-acid formula [H⁺] = √(Kₐ[HA]) once base has been added.",
                 "Forgetting that the salt is fully dissociated, so [A⁻] = [salt].",
             ]),
             ("check", [
                 ("Why is the pH at equivalence above 7 for ethanoic acid + NaOH?", "The salt's anion, CH₃COO⁻, is a weak base and accepts H⁺ from water, producing OH⁻."),
                 ("Explain how the carbonic acid–hydrogencarbonate buffer controls blood pH.", "H₂CO₃ ⇌ H⁺ + HCO₃⁻. Added H⁺ reacts with HCO₃⁻ (shifts left); added OH⁻ reacts with H⁺ and H₂CO₃ dissociates (shifts right), keeping pH about 7.4."),
             ]),
         ]),
]
