"""Module 2.1.4 Acids and 2.1.5 Redox."""
from gen.model import Q, P, M, T

QUESTIONS = [
    # ------------------------------------------------------------------ 2.1.4
    Q("214-01", "acids", title="Identifying a dibasic acid by titration",
      intro="A student is given a sample of a solid dibasic acid, {H2X}. The student dissolves 1.575 g of {H2X} in water and makes the solution up to 250.0 cm^3. "
            "The student titrates 25.0 cm^3 portions of this solution with 0.100 mol dm^-3 sodium hydroxide.<br>{H2X}(aq) + 2NaOH(aq) -> {Na2X}(aq) + 2{H2O}(l)",
      figs=[T(["", "Rough", "Trial 1", "Trial 2", "Trial 3"], [["Final reading / cm^3", "25.60", "25.15", "25.30", "24.95"],
                                                              ["Initial reading / cm^3", "0.20", "0.20", "0.30", "0.05"],
                                                              ["Titre / cm^3", "25.40", "24.95", "25.00", "24.90"]], caption="Table 1.1")],
      parts=[
          P("Calculate the mean titre the student should use. Show which results you have used.", 1, ["mean of 24.95, 25.00 and 24.90 = 24.95 cm^3", "Note: rough titre must not be used"], d=1,
            answer="24.95", unit="cm^3"),
          P("Determine the relative molecular mass of {H2X}.", 4,
            ["n(NaOH) = 0.100 × 24.95/1000 = 2.495 × 10^-3 mol", "n({H2X}) in 25.0 cm^3 = 1.2475 × 10^-3 mol",
             "n({H2X}) in 250.0 cm^3 = 1.2475 × 10^-2 mol", "M_r = 1.575 / 1.2475 × 10^-2 = 126"], d=3, answer="126", unit=""),
          P("The acid {H2X} is a hydrated form of ethanedioic acid, {H2C2O4•nH2O}.<br>Use your answer to (b) to find the value of <i>n</i>.", 1,
            ["(126 – 90.0)/18.0 = 2", "ALLOW ECF from (b)"], d=3, answer="2", unit=""),
          P("Describe how the student should make up the 250.0 cm^3 standard solution from the weighed solid.", 3,
            ["dissolve the solid in a beaker using (less than 250 cm^3 of) distilled water", "transfer to a 250 cm^3 volumetric flask, rinsing the beaker (and rod) into the flask",
             "make up to the mark with distilled water so the bottom of the meniscus is on the line", "invert / shake to mix"], d=2),
      ]),
    Q("214-02", "acids", title="Ethanoic acid in vinegar",
      intro="Vinegar is an aqueous solution of ethanoic acid, {CH3COOH}. A student dilutes 25.0 cm^3 of vinegar to 250.0 cm^3 with distilled water. "
            "25.0 cm^3 of the diluted solution needs 21.60 cm^3 of 0.100 mol dm^-3 sodium hydroxide for neutralisation.",
      parts=[
          P("Explain why ethanoic acid is described as a <b>weak</b> acid.", 1, ["it partially dissociates (into {H^+} ions) in water / solution", "IGNORE references to concentration"], d=1),
          P("Write an equation for the reaction of ethanoic acid with sodium hydroxide.", 1, ["{CH3COOH} + NaOH -> {CH3COONa} + {H2O}", "ALLOW ionic: {CH3COOH} + {OH^-} -> {CH3COO^-} + {H2O}"], d=2),
          P("Calculate the concentration of ethanoic acid in the original vinegar in g dm^-3.", 4,
            ["n(NaOH) = 0.100 × 21.60/1000 = 2.16 × 10^-3 mol = n(acid) in 25.0 cm^3 of diluted solution",
             "n(acid) in 250 cm^3 (= in 25.0 cm^3 vinegar) = 0.0216 mol", "concentration = 0.0216/0.0250 = 0.864 mol dm^-3", "× 60.0 = 51.8 g dm^-3"],
            d=3, answer="51.8", unit="g dm^-3"),
          P("The student uses a pipette with an uncertainty of ±0.04 cm^3 to measure the 25.0 cm^3 of vinegar.<br>Calculate the percentage uncertainty in this measurement.", 1,
            ["0.04/25.0 × 100 = 0.16%"], d=2, answer="0.16", unit="%"),
      ]),
    Q("214-03", "acids", title="Acids, bases and salts",
      parts=[
          P("Write the formulae of <b>two</b> common alkalis.", 1, ["any two from NaOH, KOH, {NH3}"], d=1),
          P("Explain, in terms of ions, what happens when an acid reacts with an alkali.", 1, ["{H^+} (from the acid) reacts with {OH^-} (from the alkali) to form water", "ALLOW {H^+} + {OH^-} -> {H2O}"], d=1),
          P("Write full equations, with state symbols, for the reactions of dilute nitric acid with:",
            subs=[
                P("magnesium oxide", 2, ["MgO(s) + 2{HNO3}(aq) -> {Mg(NO3)2}(aq) + {H2O}(l)", "state symbols"], d=2),
                P("potassium carbonate solution", 2, ["{K2CO3}(aq) + 2{HNO3}(aq) -> 2{KNO3}(aq) + {H2O}(l) + {CO2}(g)", "state symbols"], d=2),
                P("aqueous ammonia", 1, ["{NH3}(aq) + {HNO3}(aq) -> {NH4NO3}(aq)"], d=2),
            ]),
          P("A student adds solid calcium carbonate to dilute sulfuric acid. The effervescence soon stops even though some acid and some calcium carbonate remain.<br>Suggest why.", 2,
            ["calcium sulfate is formed which is insoluble / only slightly soluble", "it coats the calcium carbonate and prevents further reaction with the acid"], d=5),
      ]),
    Q("214-04", "acids", title="Standard solutions and titration technique (extended)", intro="A student needs to find the concentration of a solution of hydrochloric acid, which is about 0.1 mol dm^-3. "
      "The student is provided with solid anhydrous sodium carbonate, {Na2CO3}, and normal laboratory apparatus.",
      parts=[
          P("Describe how the student should prepare 250.0 cm^3 of a standard solution of sodium carbonate and use it to find the concentration of the hydrochloric acid accurately.<br>"
            "In your answer, include the mass of sodium carbonate needed and how the results are processed.", 6,
            ["<b>Mass</b>: about 0.05 mol dm^-3 suitable, so 0.0125 mol in 250 cm^3 = 1.3 g (accept 1.0–1.5 g); weigh by difference on a 2 d.p. (or better) balance",
             "<b>Solution</b>: dissolve in a beaker of distilled water; transfer with rinsings to a 250 cm^3 volumetric flask; make up to the mark (meniscus); invert to mix",
             "<b>Titration</b>: pipette 25.0 cm^3 of {Na2CO3} solution into a conical flask; add a few drops of indicator (e.g. methyl orange); fill burette with HCl; add acid until the colour just changes",
             "<b>Reliability</b>: rough titration first then add dropwise near end point; swirl; white tile; repeat until concordant titres (within 0.10 cm^3)",
             "<b>Processing</b>: mean of concordant titres; n({Na2CO3}) = mass/106.0 × 25.0/250; n(HCl) = 2 × n({Na2CO3}); [HCl] = n / (titre/1000)"],
            lor=True, d=3,
            levels=["Describes the preparation of the standard solution, the titration procedure and the processing of results in detail, including a sensible mass and steps that give accurate, concordant results. "
                    "A well-developed line of reasoning.", "Describes two of the three strands in detail, or all three with omissions; some reasoning with structure.",
                    "Simple description of one strand, or attempts at more than one; basic information, unstructured."]),
      ]),
    # ------------------------------------------------------------------ 2.1.5
    Q("215-01", "redox", title="Oxidation numbers in nitrogen and chlorine compounds",
      parts=[
          P("Give the oxidation number of nitrogen in each of the following species.",
            subs=[
                P("{NO2}", 1, ["+4"], d=1),
                P("{NH4^+}", 1, ["–3"], d=1),
                P("{N2O}", 1, ["+1"], d=2),
                P("{Mg3N2}", 1, ["–3"], d=2),
            ]),
          P("Write the formulae of:",
            subs=[
                P("sodium chlorate(V)", 1, ["{NaClO3}"], d=2),
                P("calcium chlorate(I)", 1, ["{Ca(ClO)2}"], d=3),
            ]),
          P("Name the compound {KNO2}, using a Roman numeral to show the oxidation number of nitrogen.", 1, ["potassium nitrate(III)"], d=3),
      ]),
    Q("215-02", "redox", title="Redox reactions of metals with acids",
      parts=[
          P("Aluminium reacts with dilute hydrochloric acid.",
            subs=[
                P("Write the equation for this reaction.", 1, ["2Al + 6HCl -> 2{AlCl3} + 3{H2}"], d=2),
                P("Explain, in terms of oxidation numbers, why this is a redox reaction.", 2,
                  ["Al: 0 to +3 so aluminium is oxidised", "H: +1 to 0 so hydrogen is reduced"], d=2),
            ]),
          P("Iron reacts with dilute sulfuric acid to form iron(II) sulfate and hydrogen.<br>Calculate the volume of hydrogen, in cm^3 at RTP, formed when 0.279 g of iron reacts completely.", 2,
            ["n(Fe) = 0.279/55.8 = 5.00 × 10^-3 mol = n({H2})", "volume = 5.00 × 10^-3 × 24 000 = 120 cm^3"], d=2, answer="120", unit="cm^3"),
          P("Copper reacts with concentrated nitric acid.<br>Cu + 4{HNO3} -> {Cu(NO3)2} + 2{NO2} + 2{H2O}",
            subs=[
                P("Identify the element that is reduced. Give the oxidation numbers of this element before and after the reaction.", 2,
                  ["nitrogen", "+5 to +4"], d=3),
                P("Explain why only half of the nitric acid is reduced in this reaction.", 1,
                  ["2 of the 4 N atoms stay as +5 / form nitrate ions in {Cu(NO3)2} (only 2 form {NO2})"], d=4),
            ]),
      ]),
    Q("215-03", "redox", title="Hydrides and peroxides", intro="Calcium hydride, {CaH2}, is used as a drying agent. It reacts with water as shown.<br>{CaH2} + 2{H2O} -> {Ca(OH)2} + 2{H2}",
      parts=[
          P("State the oxidation number of hydrogen in {CaH2}.", 1, ["–1"], d=2),
          P("Use oxidation numbers to explain why this reaction is <b>not</b> a disproportionation reaction even though hydrogen is both oxidised and reduced.", 2,
            ["H in {CaH2} oxidised from –1 to 0 AND H in {H2O} reduced from +1 to 0", "disproportionation needs the same element in one species to be oxidised and reduced; here the H atoms come from two different species"], d=5),
          P("Hydrogen peroxide decomposes: 2{H2O2} -> 2{H2O} + {O2}<br>Explain, using oxidation numbers, why this is a disproportionation reaction.", 2,
            ["O in {H2O2} is –1", "goes to –2 in {H2O} (reduced) AND to 0 in {O2} (oxidised)"], d=3),
      ]),
]

MCQS = [
    # 2.1.4
    M("214-M01", "acids", "Which acid is a weak acid?", ["HCl", "{HNO3}", "{H2SO4}", "{CH3COOH}"], "D", d=1, why="Ethanoic acid only partially dissociates in water."),
    M("214-M02", "acids", "Which ionic equation represents the reaction in every neutralisation of an acid by an alkali?",
      ["{H^+}(aq) + {OH^-}(aq) -> {H2O}(l)", "2{H^+}(aq) + {O^2-}(aq) -> {H2O}(l)", "{H^+}(aq) + {NH3}(aq) -> {NH4^+}(aq)", "{H3O^+}(aq) + {Cl^-}(aq) -> HCl(aq) + {H2O}(l)"], "A", d=1,
      why="Alkalis release {OH^-} in water, which combine with {H^+} from the acid."),
    M("214-M03", "acids", "What volume of 0.200 mol dm^-3 sulfuric acid exactly neutralises 25.0 cm^3 of 0.100 mol dm^-3 sodium hydroxide?",
      ["3.13 cm^3", "6.25 cm^3", "12.5 cm^3", "25.0 cm^3"], "B", d=2, why="n(NaOH) = 2.50 × 10^-3 mol; n({H2SO4}) = 1.25 × 10^-3 mol; V = 1.25 × 10^-3/0.200 = 6.25 cm^3."),
    M("214-M04", "acids", "Which salt is formed when aqueous ammonia reacts with dilute nitric acid?", ["{NH4NO3}", "{NH4NO2}", "{(NH4)2NO3}", "{NH3NO3}"], "A", d=1,
      why="{NH3} + {HNO3} -> {NH4NO3} (ammonium nitrate)."),
    M("214-M05", "acids", "Which statement(s) about a strong acid is/are correct?",
      statements=["It is completely dissociated in water.", "Its aqueous solution conducts electricity.", "Its solution always has a lower pH than a solution of a weak acid."],
      answer="B", d=2, why="pH also depends on concentration: a dilute strong acid can have a higher pH than a concentrated weak acid."),
    M("214-M06", "acids", "Which reaction produces a salt and water <b>only</b>?",
      ["Zn + 2HCl", "{CaCO3} + 2HCl", "MgO + 2HCl", "{NH3} + HCl"], "C", d=2, why="Zn gives {H2}; {CaCO3} gives {CO2}; {NH3} + HCl gives only the salt {NH4Cl}."),
    M("214-M07", "acids", "Which piece of apparatus should be used to transfer exactly 25.0 cm^3 of a solution into a conical flask for a titration?",
      ["a 25 cm^3 measuring cylinder", "a 25.0 cm^3 volumetric pipette", "a 50 cm^3 beaker", "a 250 cm^3 volumetric flask"], "B", d=1, why="A volumetric (bulb) pipette delivers a fixed volume accurately."),
    M("214-M08", "acids", "What is the concentration of hydroxide ions in 0.100 mol dm^-3 calcium hydroxide solution?",
      ["0.0500 mol dm^-3", "0.100 mol dm^-3", "0.200 mol dm^-3", "0.400 mol dm^-3"], "C", d=2, why="Each {Ca(OH)2} releases two {OH^-} ions."),
    # 2.1.5
    M("215-M01", "redox", "What is the oxidation number of chromium in {Cr2O7^2-}?", ["+3", "+6", "+7", "+12"], "B", d=1, why="2x + 7(−2) = −2, so x = +6."),
    M("215-M02", "redox", "What is the oxidation number of oxygen in hydrogen peroxide, {H2O2}?", ["–2", "–1", "0", "+1"], "B", d=1, why="Oxygen in a peroxide is −1."),
    M("215-M03", "redox", "What is the name of {KClO3}?", ["potassium chlorate(I)", "potassium chlorate(III)", "potassium chlorate(V)", "potassium chlorate(VII)"], "C", d=1,
      why="+1 + x + 3(−2) = 0 gives x = +5."),
    M("215-M04", "redox", "Which reaction is a redox reaction?",
      ["NaOH + HCl -> NaCl + {H2O}", "Mg + 2HCl -> {MgCl2} + {H2}", "{CaCO3} -> CaO + {CO2}", "{AgNO3} + NaCl -> AgCl + {NaNO3}"], "B", d=1,
      why="Mg: 0 → +2 (oxidised); H: +1 → 0 (reduced). No oxidation numbers change in the others."),
    M("215-M05", "redox", "In the reaction 2{Fe^3+} + 2{I^-} -> 2{Fe^2+} + {I2}, which species is oxidised?",
      ["{Fe^3+}", "{I^-}", "{Fe^2+}", "{I2}"], "B", d=2, why="Iodide loses electrons: −1 → 0."),
    M("215-M06", "redox", "What is the oxidation number of hydrogen in calcium hydride, {CaH2}?", ["–2", "–1", "+1", "+2"], "B", d=2,
      why="In metal hydrides hydrogen is −1 (Ca is +2)."),
    M("215-M07", "redox", "What is the formula of iron(III) chlorate(I)?", ["FeClO", "{Fe(ClO)2}", "{Fe(ClO)3}", "{Fe(ClO3)3}"], "C", d=3,
      why="Chlorate(I) is {ClO^-} (Cl is +1); three are needed to balance {Fe^3+}."),
    M("215-M08", "redox", "Zinc reacts with dilute hydrochloric acid: Zn + 2HCl -> {ZnCl2} + {H2}<br>Which statement(s) is/are correct?",
      statements=["Zinc is oxidised.", "The oxidation number of hydrogen decreases.", "The oxidation number of chlorine increases."], answer="B", d=2,
      why="Zn 0 → +2; H +1 → 0; Cl stays at −1."),
]
