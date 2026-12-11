"""Data model for the OCR A Level Chemistry A (H432) question bank.

Text markup (see gen/chem.py):
  {H2SO4}  {SO4^2-}  {[Cu(H2O)6]^2+}  {CuSO4•5H2O}   chemical formulae (auto subscripts / charges)
  mol dm^-3   J K^-1 mol^-1                              superscripts outside braces
  K_a  E_a  t_{1/2}  ∆_fH                                subscripts
  ->  <=>                                                → and ⇌
  <b>..</b> <i>..</i>                                    emphasis (OCR prints key words in bold)

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).
"""
from dataclasses import dataclass, field
from typing import List, Optional, Union, Tuple


# ----------------------------------------------------------------------------- figures
@dataclass
class T:
    """Table.  blank=True: an answer table the candidate completes (cells '' are blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class S:
    """Skeletal (or displayed, explicit=True) formula drawn by RDKit from SMILES."""
    smiles: str
    label: str = ""
    explicit: bool = False      # draw all C and H atoms (displayed formula)
    size: Tuple[int, int] = (300, 190)
    carbons: bool = False       # label every carbon (useful for numbering)


@dataclass
class Scheme:
    """A row of structures / text joined by arrows, e.g. a synthesis or reaction.
    items: S objects or strings; strings beginning with '->' are arrows (text after it is printed over the arrow)."""
    items: list
    caption: str = ""


@dataclass
class C:
    """Line / scatter chart on graph paper.  series: {label: [(x, y), ...]}.
    style 'line' joins points, 'curve' draws a smooth curve, 'points' plots crosses only, 'bars' for a bar chart."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    blank: bool = False         # empty axes for the candidate to plot on
    size: Tuple[float, float] = (6.0, 3.8)


@dataclass
class Sp:
    """Spectrum.  kind 'ir' peaks=[(wavenumber, depth 0-1, half-width, )]; 'h1' peaks=[(ppm, multiplicity n, relative area)];
    'c13' peaks=[(ppm, height)]; 'ms' peaks=[(m/z, relative abundance %)]."""
    kind: str
    peaks: list
    caption: str = ""
    title: str = ""


@dataclass
class Ax:
    """Ready-drawn axes for a sketch, as OCR prints them.
    kind 'enthalpy'  : enthalpy against progress of reaction; levels=(reactants, products) labels draws the two levels
                       (exo=True puts products lower); 'boltzmann': number of molecules against energy, curve=True draws
                       one distribution and ea=True marks E_a; 'sketch': plain axes with x/y labels (e.g. rate against concentration)."""
    kind: str
    x: str = ""
    y: str = ""
    levels: Optional[Tuple[str, str]] = None
    exo: bool = True
    curve: bool = False
    ea: bool = False
    caption: str = ""


@dataclass
class TLC:
    """A developed TLC plate: lanes = [(label, [spot distances in cm]), ...], solvent front distance in cm."""
    lanes: list
    front: float = 8.0
    caption: str = ""


Figure = Union[T, S, Scheme, C, Sp, Ax, TLC]


# ----------------------------------------------------------------------------- questions
@dataclass
class P:
    """One part of a question: (a), or with subs=[...] the lead-in to (a)(i), (a)(ii) ...

    ms    marking points, one mark each (OCR prints a tick per point).  More points than marks
          means 'any n from'.  Lines beginning 'ALLOW', 'IGNORE', 'DO NOT ALLOW' or 'Note' go into the
          guidance column instead of earning a mark.
    answer  final answer for calculations (shown as 'FIRST CHECK THE ANSWER ON THE ANSWER LINE').
    unit    printed after the answer line ('' = an answer line with no unit; None = no answer line).
    lor     6-mark level-of-response question (OCR asterisk *): ms is indicative content and
            'levels' (optional) overrides the default level descriptors.
    draw    leave a box to draw a structure / mechanism / diagram (height in lines).
    """
    text: str
    marks: int = 0
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    unit: Optional[str] = None
    lines: Optional[int] = None
    lor: bool = False
    levels: Optional[List[str]] = None
    draw: int = 0
    subs: List["P"] = field(default_factory=list)
    figs: List[Figure] = field(default_factory=list)
    after: str = ""             # text printed after the figures (e.g. the actual instruction)
    ao: str = ""
    alabel: str = ""            # label before a calculation's answer line, e.g. "pH =" (auto-chosen if blank)
    box: Optional[bool] = None  # draw a frame round the drawing space (auto: True when drawing a structure)

    def leaves(self):
        return [x for s in self.subs for x in s.leaves()] if self.subs else [self]

    @property
    def total(self):
        return sum(s.total for s in self.subs) if self.subs else self.marks


@dataclass
class Q:
    id: str
    topic: str                       # primary topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)   # other topics it draws on (synoptic)
    title: str = ""
    p3: bool = False                 # written for H432/03 Unified chemistry

    def leaves(self):
        return [x for p in self.parts for x in p.leaves()]

    @property
    def marks(self):
        return sum(p.total for p in self.parts)

    @property
    def lor(self):
        return sum(1 for l in self.leaves() if l.lor)

    @property
    def d(self):
        ls = self.leaves()
        tot = sum(l.marks for l in ls) or 1
        return max(1, min(5, round(sum(l.d * l.marks for l in ls) / tot + 0.01)))


STATEMENT_OPTIONS = ["1, 2 and 3", "Only 1 and 2", "Only 2 and 3", "Only 1"]


@dataclass
class M:
    """Section A multiple-choice question (1 mark).  statements=[...] gives OCR's '1, 2 and 3 /
    Only 1 and 2 / Only 2 and 3 / Only 1' format.  An option beginning 'smiles:' is drawn as a structure."""
    id: str
    topic: str
    stem: str
    options: List[str] = field(default_factory=list)
    answer: str = "A"
    d: int = 2
    why: str = ""
    statements: List[str] = field(default_factory=list)
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    table_options: Optional[List[str]] = None   # header for options laid out as table rows (cells split on '|')

    def __post_init__(self):
        if self.statements and not self.options:
            self.options = list(STATEMENT_OPTIONS)

    marks = 1
    lor = 0


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); keys = key terms/equations;
    mistakes = where marks are lost; examples = worked examples (question, [steps])."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
    examples: List[Tuple[str, List[str]]] = field(default_factory=list)
