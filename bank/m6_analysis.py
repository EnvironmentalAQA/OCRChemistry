"""Module 6.3 Analysis: 6.3.1 chromatography and qualitative analysis, 6.3.2 spectroscopy (NMR and combined techniques)."""
from gen.model import Q, P, M, T, S, C, Sp

H1_BUTANONE = Sp("h1", [(2.45, 4, 2, "2"), (2.13, 1, 3, "3"), (1.05, 3, 3, "3")])
H1_ETHYLBUT = Sp("h1", [(4.12, 4, 2, "2"), (2.27, 3, 2, "2"), (1.65, 6, 2, "2"), (1.25, 3, 3, "3"), (0.95, 3, 3, "3")])
C13_ISOPROPYLMETHANOATE = Sp("c13", [(161, 0.6), (67, 0.8), (22, 1.0)])

QUESTIONS = [
    # ------------------------------------------------------------------ 6.3.1
    Q("631-01", "chromatography-tests", title="Thin-layer chromatography",
      intro="A student uses TLC to analyse a painkiller tablet. The tablet is compared with standard samples of aspirin, caffeine and paracetamol.",
      figs=[T(["Spot", "Distance moved / cm"], [["solvent front", "8.0"], ["tablet spot 1", "3.6"], ["tablet spot 2", "5.6"], ["aspirin", "5.6"], ["caffeine", "2.0"], ["paracetamol", "3.6"]], caption="Table 1.1")],
      parts=[
          P("Calculate the R_f value of tablet spot 1.", 1, ["R_f = 3.6/8.0 = 0.45"], d=1, answer="0.45", unit=""),
          P("Identify the substances present in the tablet. Explain your answer.", 2, ["paracetamol and aspirin", "spots have the same R_f values / distances as the standards"], d=1),
          P("Explain how the components are separated in TLC.", 2, ["components have different affinities for / are adsorbed to different extents by the stationary phase (silica / alumina)",
                                                                   "and different solubilities in the mobile phase (solvent), so they move different distances"], d=2),
          P("Give <b>two</b> precautions the student should take when setting up the TLC plate, with a reason for each.", 2,
            ["draw the baseline in pencil – ink would also be separated", "solvent level below the baseline – spots would dissolve into the solvent", "cover the beaker – solvent vapour saturates the air / stops evaporation"], d=2),
          P("The spots are colourless. Suggest how the student could see them.", 1, ["UV lamp (fluorescent plate) / iodine vapour"], d=1),
      ]),
    Q("631-02", "chromatography-tests", title="Gas chromatography",
      intro="A mixture of three esters, <b>E</b>, <b>F</b> and <b>G</b>, is analysed by gas chromatography.",
      figs=[T(["Ester", "Retention time / min", "Relative peak area"], [["E", "2.4", "3.2"], ["F", "3.9", "4.8"], ["G", "5.6", "8.0"]], caption="Table 2.1")],
      parts=[
          P("Explain what is meant by <b>retention time</b>.", 1, ["the time taken for a component to pass from the injection point / inlet to the detector"], d=1),
          P("Calculate the percentage of each ester in the mixture. Assume the peak area is proportional to the amount.", 2, ["total area = 16.0", "E 20%, F 30%, G 50%"], d=1),
          P("Ester <b>G</b> has the longest retention time. Suggest <b>one</b> property of <b>G</b> that could explain this.", 1,
            ["highest boiling point / largest M_r / most soluble in the liquid stationary phase"], d=2),
          P("A calibration curve is prepared using solutions of <b>G</b> of known concentration.",
            figs=[T(["Concentration of G / mol dm^-3", "0.10", "0.20", "0.30", "0.40", "0.50"], [["Peak area", "1.9", "4.0", "6.1", "7.9", "10.0"]], caption="Table 2.2")],
            subs=[
                P("Explain why a calibration curve is needed.", 1, ["peak area depends on the detector response to each compound, so the area must be related to known concentrations"], d=3),
                P("A sample gives a peak area for <b>G</b> of 6.6. Use <b>Table 2.2</b> to estimate the concentration of <b>G</b>.", 1, ["0.33 mol dm^-3 (ALLOW 0.32–0.34)"], d=2, answer="0.33", unit="mol dm^-3"),
            ]),
      ]),
    Q("631-03", "chromatography-tests", title="Identifying organic compounds by test-tube tests (extended)",
      intro="Six unlabelled bottles each contain one of the following liquids:<br>hex-1-ene, 1-bromohexane, phenol (in solution), hexanal, hexan-2-one, hexanoic acid.",
      parts=[
          P("Describe a sequence of chemical tests that would identify each compound. For each test give the reagent and the observation for a positive result.", 6,
            ["<b>Carboxylic acid</b>: {Na2CO3}(aq) – effervescence, gas turns limewater milky (hexanoic acid only)",
             "<b>Phenol</b>: weakly acidic (no fizz with carbonate) – decolourises bromine water forming a white precipitate; ALLOW dissolves in NaOH(aq)",
             "<b>Alkene</b>: bromine water decolourised (orange to colourless) without a precipitate – hex-1-ene",
             "<b>Carbonyls</b>: 2,4-DNP gives an orange precipitate with hexanal and hexan-2-one; Tollens' reagent gives a silver mirror only with hexanal (or acidified dichromate turns green only with hexanal)",
             "<b>Haloalkane</b>: warm with {AgNO3}(aq) in ethanol – cream precipitate (AgBr) with 1-bromohexane"],
            lor=True, d=3,
            levels=["A logical sequence of tests with correct reagents and observations that identifies all six compounds unambiguously.",
                    "Tests with correct reagents and observations that identify at least four compounds.", "Some correct tests for one to three compounds."]),
      ]),
    # ------------------------------------------------------------------ 6.3.2
    Q("632-01", "nmr-spectroscopy", title="Carbon-13 NMR of esters and acids",
      intro="Compounds <b>A</b>–<b>D</b> are isomers with the molecular formula {C4H8O2}.",
      figs=[S("CCCC(=O)O", "A"), S("CC(C)C(=O)O", "B"), S("CC(=O)OCC", "C"), S("CC(C)OC=O", "D")],
      parts=[
          P("State the number of peaks in the carbon-13 NMR spectrum of each compound.", 2, ["A: 4 AND B: 3", "C: 4 AND D: 3"], d=2),
          P("The carbon-13 NMR spectrum of one of the isomers is shown. Identify the compound. Explain your answer using the Data Sheet.", 3,
            ["D", "3 peaks so B or D; peak at 161 ppm = C=O of ester / acid; peak at 67 ppm = C–O (carbon bonded to O of an ester), only present in D",
             "peak at 22 ppm = two equivalent {CH3} carbons"], d=3, figs=[Sp("c13", C13_ISOPROPYLMETHANOATE.peaks, caption="Figure 1.1")]),
          P("Explain why the carbon-13 NMR spectrum of <b>C</b> shows four peaks.", 1, ["four carbon atoms in different environments (no two equivalent)"], d=2),
          P("State why tetramethylsilane (TMS) is used in NMR spectroscopy.", 1, ["standard / reference for chemical shift (δ = 0)", "ALLOW gives a single strong peak away from others; inert; volatile"], d=1),
      ]),
    Q("632-02", "nmr-spectroscopy", title="Proton NMR of ethyl ethanoate and ethanol",
      parts=[
          P("Predict the proton NMR spectrum of ethyl ethanoate, {CH3COOCH2CH3}. For each peak give the approximate chemical shift, relative peak area and splitting pattern.", 3,
            ["{CH3}C=O: δ 2.0–2.1, area 3, singlet", "{OCH2}: δ 4.0–4.2, area 2, quartet", "{CH3} (of ethyl): δ 1.2–1.3, area 3, triplet"], d=3,
            figs=[T(["Proton environment", "Chemical shift, δ / ppm", "Relative peak area", "Splitting"], [["", "", "", ""], ["", "", "", ""], ["", "", "", ""]], blank=True)], draw=1),
          P("Explain why the {CH2} peak is a quartet.", 1, ["it is adjacent to a {CH3} group with 3 (non-equivalent) H, n + 1 = 4"], d=2),
          P("NMR spectra are run in solvents such as {CDCl3}. Explain why.", 1, ["{CDCl3} has no H atoms, so does not give a peak in the proton NMR spectrum"], d=2),
          P("The proton NMR spectrum of ethanol is run, then the sample is shaken with {D2O} and the spectrum run again. Describe and explain the difference.", 2,
            ["the O–H peak disappears", "the H on O is exchanged for D (O–D), which does not show in the proton spectrum"], d=3),
      ]),
    Q("632-03", "nmr-spectroscopy", title="Identifying a ketone from its proton NMR spectrum",
      intro="Compound <b>H</b>, {C4H8O}, gives an orange precipitate with 2,4-DNP but does not react with Tollens' reagent. Its proton NMR spectrum is shown in <b>Figure 3.1</b>. "
            "The numbers on the spectrum are the relative peak areas.",
      figs=[Sp("h1", H1_BUTANONE.peaks, caption="Figure 3.1")],
      parts=[
          P("What can be deduced from the reactions of <b>H</b>?", 2, ["2,4-DNP: carbonyl group (C=O)", "no reaction with Tollens': not an aldehyde, so a ketone"], d=1),
          P("Use <b>Figure 3.1</b> to identify <b>H</b>. Explain how each peak supports your answer.", 4,
            ["H is butanone, {CH3COCH2CH3}", "δ 2.45, quartet, 2H: {CH2} next to C=O, split by adjacent {CH3}", "δ 2.13, singlet, 3H: {CH3}C=O with no adjacent H",
             "δ 1.05, triplet, 3H: {CH3} next to {CH2}"], d=3),
          P("Predict the number of peaks in the carbon-13 NMR spectrum of <b>H</b>, and the approximate chemical shift of the peak at the highest δ.", 2, ["4 peaks", "about 205–210 ppm (ketone C=O; ALLOW 190–220)"], d=2),
          P("An isomer of <b>H</b> gives a positive result with Tollens' reagent and shows a doublet at δ 1.1 (6H) in its proton NMR spectrum. Identify this isomer.", 1, ["2-methylpropanal, {(CH3)2CHCHO}"], d=4),
      ]),
    Q("632-04", "nmr-spectroscopy", title="Distinguishing isomers by NMR",
      parts=[
          P("Propan-1-ol and propan-2-ol can be distinguished by carbon-13 NMR. Explain how.", 2, ["propan-1-ol: 3 peaks (3 carbon environments)", "propan-2-ol: 2 peaks (the two {CH3} carbons are equivalent)"], d=2),
          P("Predict the splitting pattern for the CH proton (on C2) of propan-2-ol, ignoring coupling to the OH proton. Explain your answer.", 2, ["heptet / multiplet of 7", "6 equivalent H on the two adjacent {CH3} groups: 6 + 1 = 7"], d=4),
          P("Predict the number of peaks and the relative peak areas in the proton NMR spectrum of propan-1-ol.", 2, ["4 peaks", "3 : 2 : 2 : 1"], d=3),
          P("1,2-Dimethylbenzene and 1,4-dimethylbenzene are isomers. Predict the number of peaks in the carbon-13 NMR spectrum of each.", 2, ["1,2-dimethylbenzene: 4", "1,4-dimethylbenzene: 3"], d=4),
      ]),
    Q("632-05", "nmr-spectroscopy", title="Deducing a structure from combined data (extended)",
      intro="Compound <b>J</b> has the following composition by mass: C, 62.07%; H, 10.34%; O, 27.59%. Its mass spectrum has a molecular ion peak at m/z = 116. "
            "Its IR spectrum has a strong absorption at 1740 cm^-1 and no broad absorption above 3000 cm^-1. The proton NMR spectrum is shown in <b>Figure 5.1</b>; the numbers are relative peak areas.",
      figs=[Sp("h1", H1_ETHYLBUT.peaks, caption="Figure 5.1")],
      parts=[
          P("Use all the information to deduce the structure of compound <b>J</b>. Explain how each piece of evidence supports your answer.", 6,
            ["<b>Formula</b>: C 62.07/12.0 = 5.17; H 10.34/1.0 = 10.34; O 27.59/16.0 = 1.72 → ratio 3 : 6 : 1, empirical formula {C3H6O} (58); M_r 116 so molecular formula {C6H12O2}",
             "<b>IR</b>: 1740 cm^-1 = C=O; no O–H (no broad peak) so an ester, not a carboxylic acid",
             "<b>NMR</b>: δ 4.12 quartet (2H) = {OCH2} next to {CH3}; δ 1.25 triplet (3H) = {CH3} of an ethyl ester group",
             "δ 2.27 triplet (2H) = {CH2}C=O next to {CH2}; δ 1.65 multiplet / sextet (2H) = {CH2} between {CH2} and {CH3}; δ 0.95 triplet (3H) = {CH3} next to {CH2}",
             "<b>Structure</b>: ethyl butanoate, {CH3CH2CH2COOCH2CH3}"],
            lor=True, d=4,
            levels=["Correct molecular formula from the data, uses IR to identify an ester, assigns all NMR peaks (shift, splitting, area) AND gives the correct structure.",
                    "Correct structure with partial explanation, or a reasoned analysis of most data leading to a closely related ester.", "Some correct deductions (e.g. empirical formula, C=O present) but no coherent structure."]),
      ]),
]

MCQS = [
    # 6.3.1
    M("631-M01", "chromatography-tests", "A spot moves 2.7 cm and the solvent front moves 7.5 cm. What is the R_f value?", ["0.28", "0.36", "2.78", "4.8"], "B", d=1, why="2.7/7.5 = 0.36."),
    M("631-M02", "chromatography-tests", "Which reagent is used to test for a haloalkane?", ["aqueous silver nitrate in ethanol", "bromine water", "Tollens' reagent", "sodium carbonate"], "A", d=1,
      why="Hydrolysis releases halide ions, which precipitate as silver halides."),
    M("631-M03", "chromatography-tests", "Which compound gives an orange colour change to green with acidified potassium dichromate?", ["propanone", "2-methylpropan-2-ol", "propan-1-ol", "propanoic acid"], "C", d=1,
      why="Primary and secondary alcohols and aldehydes are oxidised."),
    M("631-M04", "chromatography-tests", "In gas chromatography, what is the stationary phase usually?", ["a liquid on an inert solid support", "an inert gas", "silica on a glass plate", "water"], "A", d=2,
      why="The carrier gas is the mobile phase."),
    M("631-M05", "chromatography-tests", "Which compound reacts with both sodium carbonate and bromine water?", ["phenol", "hex-2-enoic acid", "hexanoic acid", "hex-1-ene"], "B", d=3,
      why="It has both a carboxylic acid group and a C=C bond."),
    M("631-M06", "chromatography-tests", "Which statement(s) about TLC is/are correct?",
      statements=["R_f values depend on the solvent used.", "A substance with a higher R_f is less strongly adsorbed to the stationary phase.", "The baseline is drawn in ink."], answer="B", d=2,
      why="Ink would separate too; pencil is used."),
    # 6.3.2
    M("632-M01", "nmr-spectroscopy", "How many peaks are in the carbon-13 NMR spectrum of pentan-3-one?", ["2", "3", "4", "5"], "B", d=2, why="Symmetric: {CH3}, {CH2}, C=O."),
    M("632-M02", "nmr-spectroscopy", "What is the splitting pattern of the {CH3} protons in {CH3CH2Cl}?", ["singlet", "doublet", "triplet", "quartet"], "C", d=1, why="Two adjacent H: n + 1 = 3."),
    M("632-M03", "nmr-spectroscopy", "Which compound has only one peak in its proton NMR spectrum?", ["propanone", "propanal", "ethanol", "methyl ethanoate"], "A", d=2, why="All six H in propanone are equivalent."),
    M("632-M04", "nmr-spectroscopy", "What is the purpose of adding {D2O} to an NMR sample?", ["to dissolve the sample", "to identify O–H or N–H protons", "to act as the standard", "to remove water"], "B", d=1,
      why="OH/NH protons exchange with D and their peak disappears."),
    M("632-M05", "nmr-spectroscopy", "Which compound gives a proton NMR spectrum with peak areas in the ratio 6 : 1?", ["propan-2-ol", "2-methylpropane", "propane", "2-chloropropane"], "D", d=3,
      why="Two equivalent {CH3} (6H) and one CH (1H); propan-2-ol also has an OH peak (6 : 1 : 1) and 2-methylpropane is 9 : 1."),
    M("632-M06", "nmr-spectroscopy", "In which range would the proton on the C=O of an aldehyde appear?", ["0.5–2.0 ppm", "2.0–3.0 ppm", "6.5–8.0 ppm", "9.5–10.0 ppm"], "D", d=1, why="Aldehyde H is strongly deshielded."),
    M("632-M07", "nmr-spectroscopy", "Which statement(s) about TMS is/are correct?",
      statements=["It gives a single peak.", "It is used as the solvent.", "It contains deuterium atoms."], answer="D", d=1, why="TMS is the reference (δ = 0); deuterated solvents such as {CDCl3} are used as the solvent."),
    M("632-M08", "nmr-spectroscopy", "How many peaks are in the carbon-13 NMR spectrum of methylbenzene?", ["4", "5", "6", "7"], "B", d=3,
      why="{CH3}, C1, C2/C6, C3/C5 and C4: five environments."),
]
