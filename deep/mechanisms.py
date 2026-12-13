"""A* deep dives: organic reaction mechanisms (OCR Chemistry A H432), with curly-arrow animations."""
from _svg import *


def A(x, y, s, size=22, **a):
    """An atom or group label."""
    return text(x, y, s, size, weight="700", **a)


def B(x1, y1, x2, y2, **a):
    """A single bond."""
    return line(x1, y1, x2, y2, "ink", 2.5, arrow=False, **a)


def curly(d, **a):
    return path(d, "red", 2.4, arrow=True, **a)


def charge(x, y, s, color="blue", **a):
    return text(x, y, s, 15, weight="700", fill=C[color], **a)


# ---------------------------------------------------------------- electrophilic addition (HBr + ethene)
EA = svg(780, 360,
    A(220, 230, "C"), A(320, 230, "C"),
    B(205, 222, 170, 195), B(205, 240, 170, 268), A(160, 185, "H", 18), A(160, 280, "H", 18),
    B(335, 222, 368, 195), B(335, 240, 368, 268), A(378, 185, "H", 18), A(378, 280, "H", 18),
    g(B(236, 224, 304, 224), B(236, 236, 304, 236), only="1 2"),
    g(B(236, 230, 304, 230), only="3 4 5"),
    # H-Br
    g(A(270, 120, "H", 18), B(270, 104, 270, 66), A(270, 50, "Br", 18), charge(292, 122, "δ+"), charge(296, 46, "δ−", "red"), only="1 2"),
    g(curly("M262,222 C238,180 246,146 262,132"), curly("M278,86 C306,82 304,60 290,52"), only="2"),
    # carbocation + bromide
    g(B(220, 214, 220, 168), A(220, 152, "H", 18), only="3 4 5"),
    g(charge(345, 210, "+", "blue"), only="3 4"),
    g(A(470, 120, "Br", 20), charge(498, 104, "−", "red"), text(452, 108, "••", 13, weight="700"), only="3 4"),
    g(curly("M452,116 C420,140 370,170 334,214"), only="4"),
    g(B(320, 214, 320, 170), A(320, 152, "Br", 18), only="5"),
    g(text(560, 230, "bromoethane", 17, weight="700", fill=C["green"]), only="5"),
    g(text(560, 230, "carbocation|intermediate", 15, weight="700", fill=C["blue"]), only="3"),
    g(text(560, 300, "π electrons attack H (δ+);|H–Br breaks heterolytically", 13, cls="mu"), only="2"),
)
EA_CAPS = [
    "Ethene has a <b>C=C double bond</b>: a σ bond plus a <b>π bond</b>, whose electron density lies above and below the plane. H–Br is <b>polar</b> (Br is more electronegative): H is δ+.",
    "The π bond (high electron density) <b>attacks the δ+ hydrogen</b>, so H–Br is the electrophile. At the same time the H–Br bond breaks <b>heterolytically</b>: both electrons go to Br. "
    "Each curly arrow starts at a bond or lone pair and ends where the electron pair goes.",
    "This forms a <b>carbocation</b> (positive carbon) and a <b>bromide ion, Br⁻</b>, which has a lone pair.",
    "The <b>lone pair on Br⁻</b> is donated to the positive carbon, forming a new C–Br bond.",
    "Product: <b>bromoethane</b>. With an unsymmetrical alkene (propene) the major product comes from the <b>more stable carbocation</b> (Markownikoff).",
]

# ---------------------------------------------------------------- nucleophilic substitution (OH- + bromoethane)
SN = svg(780, 320,
    A(380, 170, "C"), B(380, 152, 380, 110), A(380, 92, "CH₃", 18),
    B(366, 182, 340, 222), A(332, 238, "H", 18), B(394, 182, 420, 222), A(428, 238, "H", 18),
    g(B(396, 170, 470, 170), A(492, 170, "Br", 20), charge(372, 136, "δ+", "blue"), charge(496, 144, "δ−", "red"), only="1 2"),
    g(A(170, 170, "HO", 20), charge(150, 146, "−", "red"), text(194, 158, "••", 13, weight="700"), only="1 2"),
    g(curly("M198,166 C250,140 320,140 362,162"), curly("M436,162 C454,138 482,140 490,152"), only="2"),
    g(A(284, 170, "HO", 20), B(306, 170, 364, 170), only="3"),
    g(A(600, 170, "Br", 20), charge(624, 150, "−", "red"), only="3"),
    g(text(400, 290, "ethanol + bromide ion", 16, weight="700", fill=C["green"]), only="3"),
)
SN_CAPS = [
    "In bromoethane the C–Br bond is <b>polar</b>: carbon is <b>δ+</b>. The hydroxide ion is a <b>nucleophile</b>: an electron-pair donor with a lone pair.",
    "The OH⁻ lone pair attacks the δ+ carbon <b>from the side opposite the halogen</b>. The C–Br bond breaks <b>heterolytically</b>, with both electrons going to Br.",
    "Products: <b>ethanol</b> and a <b>bromide ion</b>. The reaction is hydrolysis (aqueous NaOH, heated under reflux).",
]

# ---------------------------------------------------------------- electrophilic substitution (nitration of benzene)
RC = (300, 210)
HEX = [polar(*RC, 80, a) for a in range(-90, 270, 60)]
HEXP = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in HEX) + " Z"
TOP = HEX[0]
NIT = svg(780, 400,
    path(HEXP, "ink", 2.5),
    g(f'<circle cx="{RC[0]}" cy="{RC[1]}" r="48" fill="none" stroke="#6b7280" stroke-width="2.5"/>', only="1 2 5"),
    g(arc(*RC, 48, -30, 210, "ink", 2.5, arrow=False), charge(RC[0], RC[1] + 6, "+", "blue"), only="3 4"),
    # nitronium ion
    g(A(300, 50, "NO₂", 22), charge(334, 34, "+", "blue"), only="1 2"),
    g(curly(f"M{RC[0]},{RC[1] - 52} C280,140 280,100 296,70"), only="2"),
    # intermediate substituents on top carbon
    g(B(TOP[0], TOP[1], TOP[0] + 36, TOP[1] - 48), A(TOP[0] + 50, TOP[1] - 66, "NO₂", 18), only="3 4 5"),
    g(B(TOP[0], TOP[1], TOP[0] - 36, TOP[1] - 48), A(TOP[0] - 46, TOP[1] - 62, "H", 18), only="3 4"),
    g(curly(f"M{TOP[0] - 20},{TOP[1] - 26} C{TOP[0] - 50},{TOP[1] + 10} {TOP[0] - 30},{TOP[1] + 40} {TOP[0] - 8},{TOP[1] + 50}"), only="4"),
    g(A(150, 90, "H⁺", 20), only="5"),
    g(text(600, 200, "nitrobenzene|+ H⁺", 16, weight="700", fill=C["green"]), only="5"),
    g(text(600, 200, "intermediate:|delocalisation|partly broken", 14, weight="700", fill=C["blue"]), only="3"),
    g(text(600, 200, "HNO₃ + H₂SO₄|→ NO₂⁺ + HSO₄⁻ + H₂O", 14, weight="700", fill=C["purple"]), only="1"),
    g(text(600, 200, "H⁺ + HSO₄⁻ → H₂SO₄|(catalyst regenerated)", 14, weight="700", fill=C["purple"]), only="5"),
)
NIT_CAPS = [
    "Concentrated H₂SO₄ and HNO₃ (50 °C) generate the electrophile, the <b>nitronium ion NO₂⁺</b>: HNO₃ + H₂SO₄ → NO₂⁺ + HSO₄⁻ + H₂O.",
    "Electrons from the <b>delocalised π system</b> are attracted to NO₂⁺: the curly arrow starts at the ring and ends at the N.",
    "An unstable <b>intermediate</b> forms: one carbon now has H and NO₂, and the delocalised ring is <b>partly broken</b> (horseshoe with + in the middle, open at the sp³ carbon).",
    "The <b>C–H bond breaks</b>: its electron pair moves back into the ring.",
    "<b>Delocalisation is restored</b>, which is why benzene <b>substitutes rather than adds</b>. H⁺ reacts with HSO₄⁻ to regenerate H₂SO₄, the catalyst.",
]

# ---------------------------------------------------------------- nucleophilic addition (CN- + ethanal)
NA = svg(780, 330,
    A(360, 180, "C"), B(346, 188, 300, 220), A(284, 232, "CH₃", 18), B(374, 188, 410, 220), A(420, 234, "H", 18),
    g(B(354, 162, 354, 104), B(366, 162, 366, 104), only="1 2"),
    g(B(360, 162, 360, 104), only="3 4 5"),
    A(360, 86, "O", 22),
    g(charge(384, 172, "δ+", "blue"), charge(386, 82, "δ−", "red"), only="1 2"),
    g(A(160, 150, "NC", 20), charge(140, 126, "−", "red"), text(184, 138, "••", 13, weight="700"), only="1 2"),
    g(curly("M186,146 C240,130 300,140 342,170"), curly("M352,136 C330,120 330,100 344,92"), only="2"),
    g(A(250, 170, "NC", 18), B(272, 172, 342, 178), only="3 4 5"),
    g(charge(386, 74, "−", "red"), text(338, 72, "••", 13, weight="700"), only="3 4"),
    g(A(520, 60, "H", 20), B(536, 60, 570, 60), A(594, 60, "CN", 18), charge(522, 38, "δ+", "blue"), only="4"),
    g(curly("M338,74 C380,40 470,36 508,56"), only="4"),
    g(text(360, 46, "H", 18, weight="700"), B(360, 62, 360, 72), only="5"),
    g(text(600, 220, "2-hydroxypropanenitrile|(a hydroxynitrile)", 15, weight="700", fill=C["green"]), only="5"),
)
NA_CAPS = [
    "The C=O bond is polar: carbon is <b>δ+</b>. Cyanide (from NaCN/H₂SO₄) is the nucleophile, with a lone pair on carbon.",
    "The <b>CN⁻ lone pair attacks the δ+ carbon</b>; the <b>π bond of C=O breaks</b> and its electrons move onto oxygen.",
    "This gives a negatively charged <b>alkoxide intermediate</b>, with a new C–C bond (the chain is one carbon longer).",
    "The O⁻ lone pair <b>takes an H⁺</b> (from HCN, H₂O or H⁺ in the mixture).",
    "Product: <b>2-hydroxypropanenitrile</b>. Attack can happen from <b>either face</b> of the planar C=O, so a <b>racemic mixture</b> of optical isomers forms.",
]

DEEP = [
    dict(topic="alkenes", title="Electrophilic addition, arrow by arrow",
         intro="Mechanism marks are given for <b>exactly where each curly arrow starts and ends</b>, the dipole, the intermediate and the lone pair. Step through the animation and copy it from memory.",
         blocks=[
             ("anim", "Electrophilic addition of HBr to ethene", EA, EA_CAPS),
             ("h", "Markownikoff's rule, explained properly"),
             ("steps", [
                 ("Two possible carbocations", "With propene, H can add to either carbon: giving a <b>secondary</b> carbocation (CH₃C⁺HCH₃) or a <b>primary</b> one (CH₃CH₂C⁺H₂)."),
                 ("Stability", "Alkyl groups <b>push electron density</b> (positive inductive effect) towards the positive carbon, spreading the charge. More alkyl groups = more stable carbocation: tertiary > secondary > primary."),
                 ("Result", "The more stable carbocation forms more often, so <b>2-bromopropane</b> is the major product and 1-bromopropane the minor one."),
             ]),
             ("tip", "With Br₂ (non-polar), say the π electrons <b>induce a dipole</b> in Br–Br. The intermediate is still a carbocation, and Br⁻ attacks it to give 1,2-dibromoethane."),
             ("model", "Explain why propene reacts with HBr to give mainly 2-bromopropane.", 3, [
                 "The reaction goes via a carbocation intermediate.",
                 "The secondary carbocation is more stable than the primary carbocation.",
                 "because it has more alkyl groups donating (pushing) electron density towards the positive charge, so it is formed preferentially.",
             ]),
             ("pitfalls", [
                 "Starting a curly arrow from an atom instead of from the <b>double bond</b> or a <b>lone pair</b>.",
                 "Drawing the arrow from H to the double bond (backwards). Arrows show <b>electron movement</b>.",
                 "Forgetting the lone pair and negative charge on Br⁻.",
                 "Calling H–Br a nucleophile. Here the <b>alkene</b> is the nucleophile and HBr is the <b>electrophile</b> (electron-pair acceptor).",
             ]),
             ("check", [
                 ("Why are alkenes more reactive than alkanes?", "The π bond has high electron density above and below the plane and a lower bond enthalpy than the σ bond, so it is easily attacked by electrophiles."),
                 ("Name the major product of 2-methylpropene + HBr and explain.", "2-bromo-2-methylpropane, via the more stable tertiary carbocation."),
             ]),
         ]),
    dict(topic="haloalkanes", title="Nucleophilic substitution and why the halogen matters",
         intro="Two ideas earn the A*: the <b>mechanism</b> drawn precisely, and the <b>bond enthalpy, not polarity</b> argument for rate.",
         blocks=[
             ("anim", "Hydrolysis of bromoethane by hydroxide ions", SN, SN_CAPS),
             ("table", ["Bond", "Bond enthalpy / kJ mol⁻¹", "Polarity", "Rate of hydrolysis"], [
                 ["C–F", "467", "most polar", "slowest (almost none)"], ["C–Cl", "346", "", "slow"],
                 ["C–Br", "290", "", "faster"], ["C–I", "228", "least polar", "fastest"],
             ]),
             ("tip", "If polarity controlled the rate, C–F would react fastest. It is the <b>slowest</b>, so <b>bond enthalpy</b> is the controlling factor: the weaker C–I bond breaks most easily."),
             ("h", "Practical: comparing rates"),
             ("steps", [
                 ("Set up", "Equal amounts of 1-chloro-, 1-bromo- and 1-iodobutane in ethanol (a common solvent) in a 50 °C water bath."),
                 ("Add", "Aqueous silver nitrate. Water acts as the nucleophile, releasing halide ions."),
                 ("Observe", "Time how long until a precipitate forms: AgI (yellow) first, then AgBr (cream), then AgCl (white)."),
             ]),
             ("model", "Explain why 1-iodobutane is hydrolysed faster than 1-chlorobutane.", 2, [
                 "The C–I bond has a lower bond enthalpy than the C–Cl bond.",
                 "So less energy is needed to break it / the C–I bond is broken more easily.",
             ]),
             ("pitfalls", [
                 "Explaining the rate by polarity or electronegativity.",
                 "Showing the OH⁻ arrow from the O atom rather than from its <b>lone pair</b>, or omitting the δ+/δ− dipole.",
                 "Forgetting that ozone depletion by CFCs is <b>radical</b> chemistry (C–Cl broken by UV), a different mechanism.",
             ]),
             ("check", [
                 ("Write equations for the catalytic breakdown of ozone by Cl radicals.", "Cl• + O₃ → ClO• + O₂; ClO• + O → Cl• + O₂. Overall O₃ + O → 2O₂; Cl• is regenerated."),
                 ("Why is ethanol used as a solvent in the silver nitrate practical?", "Haloalkanes are insoluble in water; ethanol dissolves both the haloalkane and aqueous silver nitrate."),
             ]),
         ]),
    dict(topic="aromatic", title="Benzene: why it substitutes, and the mechanism",
         intro="An A* answer explains benzene's behaviour <b>from the delocalised model</b> and draws the intermediate correctly.",
         blocks=[
             ("anim", "Nitration of benzene (electrophilic substitution)", NIT, NIT_CAPS),
             ("h", "Evidence against the Kekulé structure"),
             ("table", ["Evidence", "Kekulé (alternate C=C and C–C) predicts", "What is observed", "Delocalised model explains"], [
                 ["Bond lengths (X-ray)", "Two lengths: 0.134 and 0.154 nm", "All 0.139 nm", "All bonds identical"],
                 ["Enthalpy of hydrogenation", "3 × −120 = −360 kJ mol⁻¹", "−208 kJ mol⁻¹", "Extra stability, about 152 kJ mol⁻¹"],
                 ["Reaction with Br₂", "Decolourises quickly (addition)", "Needs a halogen carrier; substitution", "Delocalised electrons spread out: lower electron density than a C=C"],
             ]),
             ("h", "Why phenol brominates easily"),
             ("p", "A lone pair on the oxygen of phenol is <b>partially delocalised into the ring</b>, increasing its electron density. Br₂ is <b>polarised</b> more easily, so phenol reacts with bromine water at room temperature with no catalyst, giving 2,4,6-tribromophenol (white precipitate). "
                   "In benzene, the lower π electron density cannot polarise Br₂ enough, so a halogen carrier (e.g. FeBr₃) is needed to make Br⁺."),
             ("model", "Explain why benzene is more resistant to bromination than cyclohexene.", 3, [
                 "Benzene has delocalised π electrons spread over the ring; cyclohexene has localised π electrons in the C=C bond.",
                 "Benzene has a lower π electron density, so it cannot polarise Br₂ sufficiently.",
                 "So a halogen carrier is needed to generate a stronger electrophile, Br⁺.",
             ]),
             ("pitfalls", [
                 "Drawing the horseshoe open at the wrong carbon or without the + charge.",
                 "Writing that benzene has 'three double bonds'.",
                 "Forgetting to show H⁺ lost and the catalyst regenerated.",
             ]),
             ("check", [
                 ("Write the equation forming the electrophile in bromination with FeBr₃.", "Br₂ + FeBr₃ → Br⁺ + FeBr₄⁻; then H⁺ + FeBr₄⁻ → FeBr₃ + HBr regenerates the catalyst."),
                 ("Which directing effect does –NO₂ have on further substitution?", "It is 3-directing, because it is electron-withdrawing. Electron-donating groups such as OH and NH₂ are 2,4-directing."),
             ]),
         ]),
    dict(topic="carbonyls", title="Nucleophilic addition to carbonyls",
         intro="This mechanism shows up with NaBH₄ (H⁻ as the nucleophile) and NaCN/H⁺. Get the <b>three arrows and the intermediate</b> right, then link to optical isomerism.",
         blocks=[
             ("anim", "Ethanal + cyanide ions", NA, NA_CAPS),
             ("table", ["Reagent", "Nucleophile", "Product with an aldehyde", "Product with a ketone"], [
                 ["NaBH₄ (aq)", "H⁻ (hydride)", "primary alcohol", "secondary alcohol"],
                 ["NaCN / H₂SO₄", "CN⁻", "hydroxynitrile (chain + 1 C)", "hydroxynitrile (chain + 1 C)"],
             ]),
             ("tip", "Why a <b>racemic</b> mixture: the C=O group is <b>planar</b>, so the nucleophile is equally likely to attack from <b>above or below</b>, giving equal amounts of both enantiomers, so the product is not optically active."),
             ("h", "Tests to tell carbonyls apart"),
             ("table", ["Test", "Aldehyde", "Ketone"], [
                 ["2,4-DNP (Brady's reagent)", "Orange precipitate", "Orange precipitate"],
                 ["Tollens' reagent, warm", "Silver mirror (oxidised to carboxylic acid; Ag⁺ reduced to Ag)", "No change"],
             ]),
             ("model", "Outline the mechanism for the reduction of propanal by NaBH₄.", 4, [
                 "Lone pair on H⁻ attacks the δ+ carbon of the C=O.",
                 "The π bond in C=O breaks; electrons move to oxygen (curly arrow from C=O to O).",
                 "Intermediate with O⁻ (and lone pair).",
                 "O⁻ takes H⁺ from water, giving propan-1-ol.",
             ]),
             ("pitfalls", [
                 "Starting the nucleophile's arrow from the minus sign rather than the <b>lone pair</b>.",
                 "Forgetting that the C=O arrow goes to the <b>oxygen</b>.",
                 "Using H₂ instead of [H] in the overall equation for NaBH₄ reductions.",
             ]),
             ("check", [
                 ("Why is NaCN with acid used rather than HCN gas?", "HCN is a very toxic gas; NaCN/H₂SO₄ generates it in solution and provides CN⁻ nucleophiles."),
                 ("Give the equation for reducing propanone with NaBH₄.", "CH₃COCH₃ + 2[H] → CH₃CH(OH)CH₃ (propan-2-ol)."),
             ]),
         ]),
]
