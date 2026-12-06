"""Old-specification papers that still test the current H432 content.

The legacy OCR Chemistry A specification (H034/H434, examined 2009-2016) had written units F321 (Atoms, bonds and
groups), F322 (Chains, energy and resources), F324 (Rings, polymers and analysis) and F325 (Equilibria, energetics
and elements).  Almost all of it is in H432; each question is matched to the H432 topics and kept only if most of
its marks fit them.
"""
BOARD = "OCR"
SPEC = "H432"
OLD_SPEC = "OCR Chemistry A H434 (2009-2016)"
LAYOUT = "ocr"
SOURCES = [("pmt", f"a-level-chemistry/ocr-unit-{n}", u) for n, u in ((1, "F321"), (2, "F322"), (4, "F324"), (5, "F325"))]
UNITS = {
    "F321": "F321 · Atoms, bonds and groups",
    "F322": "F322 · Chains, energy and resources",
    "F324": "F324 · Rings, polymers and analysis",
    "F325": "F325 · Equilibria, energetics and elements",
}
EXPECT_TOTAL = {"F321": 60, "F322": 100, "F324": 60, "F325": 100}
OFFSPEC = []
NONUM = True        # the paper builder exports question images with the number masked (past/nonum/)
