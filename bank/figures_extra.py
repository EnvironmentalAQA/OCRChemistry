"""Exam-paper presentation added to bank questions: skeletal structures, flowcharts with boxes to fill in,
the starting structures for 'complete the mechanism' parts, ready-drawn sketch axes and TLC plates.

Key = question id; inner key = part path ('' for the whole question, 'b' for part (b), 'b.ii' for (b)(ii)).
Values: figs (added to that part), text (replaces the part's wording), after, box, alabel.
Applied by build.load_bank() before mocks are assembled, so the PDFs, online mocks and topic pages all show them."""
from gen.model import S, Scheme, Ax, TLC

ENHANCE = {
    # ------------------------------------------------------------------ Module 3 / 5 sketches
    "321-05": {"d": {"text": "Complete the enthalpy profile diagram for the reaction. Label ∆H and the activation energy, E_a.", "figs": [Ax("enthalpy")]}},
    "322-02": {"a": {"figs": [Ax("boltzmann", curve=True, ea=True, caption="Boltzmann distribution at temperature T")],
                     "after": "The Boltzmann distribution for a sample of gas at temperature T is shown above."}},
    "322-03": {"b": {"text": "Complete the enthalpy profile diagram for the decomposition of hydrogen peroxide, showing both the catalysed and uncatalysed routes. Label E_a, E_c and ∆H.",
                     "figs": [Ax("enthalpy", levels=("2{H2O2}(aq)", "2{H2O}(l) + {O2}(g)"))]}},
    "511-02": {"e": {"text": "Sketch the shape of the rate–concentration graph for this reaction on the axes below.", "figs": [Ax("sketch", x="[A] / mol dm^-3", y="rate")]}},
    "511-05": {"c": {"text": "Sketch a graph of initial rate against [{OH^-}] for this reaction on the axes below.", "figs": [Ax("sketch", x="[{OH^-}] / mol dm^-3", y="initial rate")]}},
    "110-01": {"a.i": {"alabel": "percentage uncertainty ="}, "a.ii": {"alabel": "percentage uncertainty ="}, "a.iii": {"alabel": "percentage uncertainty ="}},
    "U-06": {"b": {"alabel": "K_a ="}},
    # ------------------------------------------------------------------ Module 4
    "412-02": {"": {"figs": [S("CCCCC", "pentane"), S("CCC(C)C", "2-methylbutane"), S("CC(C)(C)C", "2,2-dimethylpropane")]}},
    "412-04": {"": {"figs": [S("CC(C)C", "2-methylpropane")]}},
    "413-01": {"b": {"text": "The reaction begins as shown below. Complete the mechanism for the formation of 2-bromopropane. Show curly arrows, relevant dipoles and the structure of the intermediate.",
                     "figs": [Scheme([S("C=CC", explicit=True), "+", "H — Br"])]}},
    "413-05": {"": {"figs": [S("C=C", "ethene", explicit=True)]}},
    "421-01": {"": {"figs": [Scheme([S("CCCO", "propan-1-ol"), "->[O]", S("CCC=O", "propanal"), "->[O]", S("CCC(=O)O", "propanoic acid")])]}},
    "421-03": {"": {"figs": [S("CCC(C)O", "butan-2-ol")]}},
    "422-01": {"b": {"text": "1-Bromobutane is heated under reflux with aqueous sodium hydroxide. Complete the mechanism for this reaction, starting from the structures below. Show curly arrows, relevant dipoles and the products.",
                     "figs": [Scheme([S("CCCCBr", "1-bromobutane"), "+   {OH^-}"])]}},
    "423-01": {"": {"figs": [Scheme([S("CCCCO", "butan-1-ol"), "->NaBr, {H2SO4}, reflux", S("CCCCBr", "1-bromobutane")])]}},
    "423-02": {"a": {"text": "Complete each flowchart to show how the conversion can be carried out in <b>two</b> stages. Draw the intermediate in the box and give the reagents and conditions for each stage."},
               "a.i": {"text": "propene → propanone", "figs": [Scheme([S("C=CC", "propene"), "->stage 1", "box", "->stage 2", S("CC(C)=O", "propanone")])]},
               "a.ii": {"text": "1-bromopropane → propanoic acid", "figs": [Scheme([S("CCCBr", "1-bromopropane"), "->stage 1", "box", "->stage 2", S("CCC(=O)O", "propanoic acid")])]},
               "a.iii": {"text": "ethanol → 1,2-dibromoethane", "figs": [Scheme([S("CCO", "ethanol"), "->stage 1", "box", "->stage 2", S("BrCCBr", "1,2-dibromoethane")])]}},
    "424-01": {"": {"figs": [S("CCCO", "propan-1-ol"), S("CCC=O", "propanal"), S("CCC(=O)O", "propanoic acid")]}},
    "424-02": {"": {"figs": [S("CCC(C)=O", "butanone")]}},
    # ------------------------------------------------------------------ Module 6
    "611-02": {"b": {"text": "Complete the mechanism for the reaction of benzene with the electrophile, starting from the structures below. Show the intermediate.",
                     "figs": [Scheme([S("c1ccccc1"), "+   {NO2^+}"])]}},
    "612-01": {"a.ii": {"text": "Complete the mechanism for the reaction, starting from the structures below. Assume the nucleophile is the hydride ion, {H^-}.",
                        "figs": [Scheme([S("CCC(C)=O", "butanone"), "+   {H^-}"])]}},
    "612-02": {"a": {"text": "Complete the mechanism for this reaction, starting from the structures below.", "figs": [Scheme([S("CC=O", "ethanal"), "+   {CN^-}"])]}},
    "612-03": {"": {"figs": [S("CCC=O", "propanal"), S("CC(C)=O", "propanone"), S("CCCO", "propan-1-ol")]}},
    "613-01": {"": {"figs": [S("CCC(=O)O", "propanoic acid")]}},
    "621-01": {"d": {"figs": [Scheme([S("[O-][N+](=O)c1ccccc1", "nitrobenzene"), "->", S("Nc1ccccc1", "phenylamine")])]}},
    "624-01": {"": {"figs": [Scheme([S("CCCBr", "1-bromopropane"), "->KCN, ethanol", S("CCCC#N", "butanenitrile")])]}},
    "624-02": {"a": {"figs": [Scheme([S("CCC=O", "propanal"), "->step 1", "box", "->step 2", S("CCC(O)C(=O)O", "2-hydroxybutanoic acid")])]}},
    "625-02": {"a": {"text": "Complete the flowchart to show a three-stage synthesis of propanoic acid from ethene. Draw the intermediates in the boxes and give the reagents and conditions for each stage.",
                     "figs": [Scheme([S("C=C", "ethene"), "->stage 1", "box", "->stage 2", "box", "->stage 3", S("CCC(=O)O", "propanoic acid")])]},
               "b": {"text": "Complete the flowchart to show a two-stage synthesis of phenylamine from benzene.",
                     "figs": [Scheme([S("c1ccccc1", "benzene"), "->stage 1", "box", "->stage 2", S("Nc1ccccc1", "phenylamine")])]}},
    "631-01": {"": {"figs": [TLC([("tablet", [3.6, 5.6]), ("aspirin", [5.6]), ("caffeine", [2.0]), ("paracetamol", [3.6])], 8.0, caption="Figure 1.1 (not to scale)")]}},
    # ------------------------------------------------------------------ Paper 3 and stretch
    "U-12": {"": {"figs": [S("NCC(=O)O", "glycine"), S("CC(N)C(=O)O", "alanine")]}},
    "U-13": {"": {"figs": [S("CC(=O)Oc1ccccc1C(=O)O", "aspirin")]}},
    "U-15": {"b": {"figs": [Scheme([S("CC(=O)Cl", "ethanoyl chloride"), "+", S("CCN", "ethylamine")])]}},
    "S-04": {"": {"figs": [S("CC(C)=O", "propanone")]}},
    "S-08": {"c": {"alabel": "yield of stage 3 ="}, "a": {"text": "Complete the flowchart to show a four-stage synthesis of 2-hydroxy-2-methylpropanoic acid from propene. Draw the intermediates in the boxes and give reagents and conditions for each stage.",
                   "figs": [Scheme([S("C=CC", "propene"), "->1", "box", "->2", "box", "->3", "box", "->4", S("CC(C)(O)C(=O)O", "product")])]}},
    "S-14": {"": {"figs": [S("CCCC(C)=O", "pentan-2-one"), S("CCC(=O)CC", "pentan-3-one")]}},
}

# Multiple-choice questions: options drawn as structures ('smiles:' options, in the same order as written) and stem figures.
ENHANCE_M = {
    "411-M01": {"figs": [S("CC(C)CC(C)C")], "stem": "What is the systematic name of the compound shown?"},
    "613-M01": {"figs": [S("CCCOC(C)=O")], "stem": "What is the name of the ester shown?"},
    "621-M04": {"options": ["smiles:CCN", "smiles:CNC", "smiles:CN(C)C", "smiles:CC(N)=O"]},
    "622-M04": {"options": ["smiles:CC(N)=O", "smiles:CC(=O)NC", "smiles:CCN", "smiles:CC(=O)N(C)C"]},
    "623-M05": {"options": ["smiles:OCCO", "smiles:NCCCC(=O)O", "smiles:C=CCl", "smiles:OC(=O)CC(=O)O"]},
    "622-M01": {"figs": [S("CCC(C)C(C)O")], "stem": "How many chiral centres are there in the molecule shown?"},
    "S-M13": {"figs": [S("OCC(O)C(O)C(O)C(O)C=O", "glucose (open-chain form)")], "stem": "How many chiral centres are there in a molecule of glucose, shown below?"},
}
