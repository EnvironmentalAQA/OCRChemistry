"""Top-up structured questions (added 2026-12-10) for the Module 1-4 topics with the fewest questions."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 1.1 practical skills
    Q("110-05", "practical-skills", title="Percentage uncertainty in a mass and volume",
      intro="A student made a standard solution by dissolving 2.65 g of anhydrous sodium carbonate in water and making the solution up to 250.0 cm<sup>3</sup> in a volumetric flask.",
      parts=[
          P("The balance reads to ±0.005 g. The student weighed the solid by difference (two readings).<br>Calculate the percentage uncertainty in the mass.", 1,
            ["(2 × 0.005 / 2.65) × 100 = 0.38 (%)", "ALLOW 0.377 (%)"], d=3, answer="0.38", unit="%"),
          P("The volumetric flask has an uncertainty of ±0.3 cm<sup>3</sup>. Calculate the percentage uncertainty in the volume.", 1,
            ["(0.3 / 250.0) × 100 = 0.12 (%)"], d=2, answer="0.12", unit="%"),
          P("Calculate the concentration of the sodium carbonate solution, in mol dm<sup>–3</sup>. Give your answer to <b>three</b> significant figures.", 2,
            ["<i>n</i>({Na2CO3}) = 2.65 / 106.0 = 0.0250 mol", "<i>c</i> = 0.0250 × (1000 / 250.0) = 0.100 mol dm<sup>–3</sup>"], d=2, answer="0.100", unit="mol dm<sup>–3</sup>"),
          P("Describe how the student should transfer the solid to the volumetric flask to make sure the concentration is accurate.", 3,
            ["dissolve solid in a beaker with (a small volume of) distilled water", "rinse the weighing bottle / beaker AND add washings to the flask",
             "make up to the mark with distilled water so the bottom of the meniscus is on the line", "invert / shake the flask to mix"], d=2),
      ]),
    # ------------------------------------------------------------------ 2.1.1 atomic structure
    Q("211-04", "atomic-structure", title="Time-of-flight evidence for isotopes of boron",
      intro="A sample of boron contains the isotopes <sup>10</sup>B and <sup>11</sup>B. Its relative atomic mass is 10.8.",
      parts=[
          P("Calculate the percentage abundance of <sup>11</sup>B in this sample.", 2,
            ["10x + 11(100 – x) = 1080", "<sup>11</sup>B = 80 (%)"], d=2, answer="80", unit="%"),
          P("Explain why <sup>10</sup>B and <sup>11</sup>B have the same chemical reactions.", 1,
            ["same number of electrons / same electron configuration"], d=1),
          P("Boron forms the compound {BF3}.<br>Calculate the relative molecular mass of {BF3} containing only <sup>11</sup>B and <sup>19</sup>F.", 1,
            ["68"], d=1, answer="68", unit=""),
          P("Complete the table for the particles shown.", 2,
            ["<sup>11</sup>B: 5 protons, 6 neutrons, 5 electrons", "<sup>19</sup>{F^-}: 9 protons, 10 neutrons, 10 electrons", "ALLOW 1 mark for 4 of the 6 numbers correct"], d=1,
            figs=[T(["", "protons", "neutrons", "electrons"], [["<sup>11</sup>B", "", "", ""], ["<sup>19</sup>{F^-}", "", "", ""]], blank=True)], lines=0, draw=1),
      ]),
    # ------------------------------------------------------------------ 2.1.2 formulae and equations
    Q("212-03", "formulae-equations", title="Writing ionic equations",
      parts=[
          P("Write the formula for each of these compounds.", 3,
            ["ammonium sulfate: {(NH4)2SO4}", "aluminium nitrate: {Al(NO3)3}", "calcium phosphate: {Ca3(PO4)2}"], d=1),
          P("Write the full equation, with state symbols, for the reaction of magnesium carbonate with dilute hydrochloric acid.", 2,
            ["{MgCO3}(s) + 2HCl(aq) → {MgCl2}(aq) + {H2O}(l) + {CO2}(g)", "correct species and balancing (1) AND state symbols (1)"], d=2),
          P("Write the ionic equation for the precipitation of silver chloride when silver nitrate solution is added to sodium chloride solution.", 1,
            ["{Ag^+}(aq) + {Cl^-}(aq) → AgCl(s)", "IGNORE state symbols"], d=2),
          P("Write the ionic equation for the neutralisation of any acid by any alkali.", 1, ["{H^+}(aq) + {OH^-}(aq) → {H2O}(l)", "IGNORE state symbols"], d=1),
      ]),
    Q("212-04", "formulae-equations", title="Equations from descriptions",
      parts=[
          P("When lithium burns in air, it reacts with nitrogen to form lithium nitride. Write the equation.", 1, ["6Li + {N2} → 2{Li3N}"], d=3),
          P("Iron(III) oxide is reduced by carbon monoxide to form iron and carbon dioxide. Write the equation.", 1, ["{Fe2O3} + 3CO → 2Fe + 3{CO2}"], d=2),
          P("Ammonia reacts with oxygen to form nitrogen monoxide, NO, and water. Write a balanced equation.", 1, ["4{NH3} + 5{O2} → 4NO + 6{H2O}"], d=3),
          P("Sodium reacts with water to form an alkaline solution and a gas. Write the equation, with state symbols.", 2,
            ["2Na(s) + 2{H2O}(l) → 2NaOH(aq) + {H2}(g)", "state symbols correct"], d=2),
      ]),
    # ------------------------------------------------------------------ 2.1.4 acids
    Q("214-05", "acids", title="Ammonia and ammonium salts",
      parts=[
          P("Explain why ammonia, {NH3}, is described as a base.", 1, ["it accepts a proton / {H^+}"], d=1),
          P("Ammonia reacts with sulfuric acid to form ammonium sulfate. Write the equation.", 1, ["2{NH3} + {H2SO4} → {(NH4)2SO4}"], d=2),
          P("25.0 cm<sup>3</sup> of 0.150 mol dm<sup>–3</sup> sulfuric acid was neutralised by aqueous ammonia.<br>Calculate the mass of ammonium sulfate that forms.", 3,
            ["<i>n</i>({H2SO4}) = 0.150 × 25.0 / 1000 = 3.75 × 10<sup>–3</sup> mol", "<i>n</i>({(NH4)2SO4}) = 3.75 × 10<sup>–3</sup> mol",
             "mass = 3.75 × 10<sup>–3</sup> × 132.1 = 0.495 g", "ALLOW ECF from incorrect moles"], d=3, answer="0.495", unit="g"),
          P("Distinguish between a strong acid and a weak acid.", 1, ["strong acid completely dissociates / ionises (in water); weak acid partially dissociates"], d=1),
      ]),
    # ------------------------------------------------------------------ 2.1.5 redox
    Q("215-04", "redox", title="Oxidation numbers and naming",
      parts=[
          P("Give the oxidation number of the underlined atom in each species.<br>(i) <u>Mn</u>{O4^-} (ii) <u>S</u>{2O3^2-} (iii) <u>Cr</u>{2O7^2-}", 3,
            ["(i) +7", "(ii) +2", "(iii) +6"], d=2),
          P("Name {NaClO3} using oxidation numbers.", 1, ["sodium chlorate(V)"], d=2),
          P("Zinc reacts with dilute sulfuric acid.<br>Write the equation and use oxidation numbers to show which element is oxidised and which is reduced.", 3,
            ["Zn + {H2SO4} → {ZnSO4} + {H2}", "Zn oxidised: 0 → +2", "H reduced: +1 → 0"], d=2),
      ]),
    # ------------------------------------------------------------------ 2.2.1 electron structure
    Q("221-03", "electron-structure", title="Sub-shells and orbitals",
      parts=[
          P("State the number of electrons that can occupy <b>(i)</b> a single orbital <b>(ii)</b> a d sub-shell <b>(iii)</b> the third shell.", 3,
            ["(i) 2", "(ii) 10", "(iii) 18"], d=1),
          P("Draw the shape of an s orbital and a p orbital.", 2, ["s: sphere", "p: dumbbell / figure-of-eight"], d=1, draw=4),
          P("Write the electron configurations, using sub-shell notation, of <b>(i)</b> a phosphorus atom <b>(ii)</b> an {Fe^3+} ion.", 2,
            ["(i) 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>3</sup>", "(ii) 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>6</sup> 3d<sup>5</sup>",
             "ALLOW [Ar] 3d<sup>5</sup> for (ii)"], d=3),
      ]),
    Q("221-04", "electron-structure", title="Electrons in boxes",
      parts=[
          P("Explain the order in which electrons fill the 2p orbitals of a nitrogen atom.", 2,
            ["electrons occupy orbitals singly (before pairing)", "with parallel / the same spin"], d=2),
          P("Explain why the 4s sub-shell fills before the 3d sub-shell.", 1, ["4s is at a lower energy (than 3d)"], d=2),
          P("Identify the element with the configuration [Ar] 3d<sup>10</sup> 4s<sup>2</sup> 4p<sup>2</sup> and state the block of the periodic table it is in.", 2,
            ["germanium / Ge", "p-block"], d=2),
          P("Chromium has the configuration [Ar] 3d<sup>5</sup> 4s<sup>1</sup>. State how this differs from the configuration you would predict.", 1,
            ["expected [Ar] 3d<sup>4</sup> 4s<sup>2</sup> / one electron moves from 4s to 3d (half-filled d sub-shell is more stable)"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.1.1 periodicity
    Q("311-05", "periodicity", title="Atomic radius and ionisation energy down Group 1",
      parts=[
          P("Define the term <b>first ionisation energy</b>.", 3,
            ["energy required to remove one electron from each atom in one mole", "of gaseous atoms", "to form one mole of gaseous 1+ ions"], d=1),
          P("Write the equation, with state symbols, for the first ionisation energy of potassium.", 1, ["K(g) → {K^+}(g) + {e^-}"], d=1),
          P("Explain why first ionisation energy decreases down Group 1.", 3,
            ["atomic radius increases / outer electron further from nucleus", "more shielding (by inner shells)", "nuclear attraction on outer electron decreases",
             "IGNORE nuclear charge increases unless outweighed"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.1.2 group 2
    Q("312-05", "group-2", title="Uses of Group 2 compounds",
      parts=[
          P("Calcium hydroxide is used in agriculture. State its use and write an equation for the reaction it carries out.", 2,
            ["neutralises acidic soil", "{Ca(OH)2} + 2{H^+} → {Ca^2+} + 2{H2O} OR with a named acid e.g. 2HCl"], d=2),
          P("Magnesium hydroxide is used in indigestion remedies. Write the equation for its reaction with hydrochloric acid.", 1,
            ["{Mg(OH)2} + 2HCl → {MgCl2} + 2{H2O}"], d=1),
          P("Describe and explain the trend in the alkalinity of the solutions formed when Group 2 metal oxides react with water.", 2,
            ["alkalinity / pH increases down the group", "hydroxides become more soluble so higher {OH^-} concentration"], d=2),
          P("Write the equation for the reaction of barium with water, including state symbols.", 2,
            ["Ba(s) + 2{H2O}(l) → {Ba(OH)2}(aq) + {H2}(g)", "state symbols"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.1.3 halogens
    Q("313-04", "halogens", title="Disproportionation and boiling points",
      parts=[
          P("Chlorine reacts with cold, dilute sodium hydroxide.<br>Write the equation and use oxidation numbers to explain why this is a disproportionation reaction.", 3,
            ["{Cl2} + 2NaOH → NaCl + NaClO + {H2O}", "Cl goes from 0 to –1 (reduced)", "AND from 0 to +1 (oxidised) - same element oxidised and reduced"], d=3),
          P("Explain why the boiling points of the halogens increase down the group.", 3,
            ["more electrons", "stronger London (dispersion) forces / induced dipole–dipole interactions", "more energy needed to break intermolecular forces"], d=2),
          P("State <b>one</b> risk and <b>one</b> benefit of adding chlorine to drinking water.", 2,
            ["benefit: kills bacteria / makes water safe to drink", "risk: chlorine is toxic / forms chlorinated hydrocarbons (carcinogens)"], d=1),
      ]),
    # ------------------------------------------------------------------ 3.1.4 qualitative analysis
    Q("314-03", "qual-analysis-ions", title="Sequence of anion tests",
      intro="A student has a solution that may contain carbonate, sulfate and halide ions.",
      parts=[
          P("Explain why the student must test for carbonate first, then sulfate, then halide ions.", 3,
            ["carbonate tested first because {BaCO3} and {Ag2CO3} are also insoluble / would give false positives",
             "sulfate before halide because {Ag2SO4} is (slightly) insoluble / would form a precipitate with {Ag^+}",
             "acid added in carbonate test removes {CO3^2-}"], d=4),
          P("Describe the test for sulfate ions, giving the positive result and the ionic equation.", 3,
            ["add barium chloride / barium nitrate solution", "white precipitate", "{Ba^2+}(aq) + {SO4^2-}(aq) → {BaSO4}(s)"], d=2),
          P("Describe a test for ammonium ions.", 2,
            ["warm with aqueous sodium hydroxide", "gas turns damp red litmus paper blue"], d=1),
      ]),
    Q("314-04", "qual-analysis-ions", title="Identifying a salt",
      intro="A white solid <b>X</b> dissolves in water. With dilute nitric acid it fizzes and gives a gas that turns limewater milky. "
            "Warming the solid with NaOH(aq) gives a gas that turns damp red litmus blue.",
      parts=[
          P("Identify <b>X</b>.", 1, ["ammonium carbonate / {(NH4)2CO3}"], d=2),
          P("Write the ionic equation for the reaction of <b>X</b> with nitric acid.", 1, ["{CO3^2-} + 2{H^+} → {CO2} + {H2O}"], d=2),
          P("A solution of a halide gave a cream precipitate with silver nitrate. Describe how the student could confirm the identity of the halide.", 2,
            ["add dilute ammonia: precipitate insoluble (not chloride)", "add concentrated ammonia: precipitate dissolves - bromide"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.2.2 rates
    Q("322-04", "rates", title="Effect of concentration and catalysts",
      parts=[
          P("Explain, in terms of collision theory, why increasing the concentration of an acid increases the rate of its reaction with magnesium.", 2,
            ["more particles per unit volume", "more frequent (successful) collisions"], d=1),
          P("Explain how a catalyst increases the rate of a reaction. Use a Boltzmann distribution in your answer.", 3,
            ["catalyst provides an alternative route with lower activation energy", "greater proportion of molecules have energy ≥ <i>E</i>_a",
             "drawn as: E_a(cat) to the left of E_a on the same curve"], d=3, draw=6),
          P("Explain why heterogeneous catalysts are important for the sustainability of chemical industry.", 2,
            ["lower temperatures needed so less energy / fossil fuel used", "fewer {CO2} emissions / catalyst not used up / alternative routes with better atom economy"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.2.3 equilibrium
    Q("323-04", "equilibrium", title="Le Chatelier and the contact process",
      intro="2{SO2}(g) + {O2}(g) ⇌ 2{SO3}(g)   ∆<i>H</i> = –197 kJ mol<sup>–1</sup>",
      parts=[
          P("State and explain the effect of increasing the pressure on the equilibrium yield of {SO3}.", 2,
            ["yield increases / equilibrium shifts right", "fewer moles of gas on the right (2 v 3)"], d=2),
          P("State and explain the effect of increasing the temperature on the equilibrium yield of {SO3}.", 2,
            ["yield decreases / equilibrium shifts left", "forward reaction is exothermic"], d=2),
          P("Write the expression for <i>K</i>_c for this equilibrium.", 1, ["<i>K</i>_c = [{SO3}]<sup>2</sup> / [{SO2}]<sup>2</sup>[{O2}]"], d=2),
          P("Explain why a compromise temperature of about 450 °C is used.", 2,
            ["lower temperature gives higher yield but rate too slow", "450 °C gives an acceptable rate and yield"], d=2),
      ]),
    # ------------------------------------------------------------------ 4.1.1 organic basics
    Q("411-05", "organic-basics", title="Empirical formula and nomenclature",
      parts=[
          P("A hydrocarbon contains 85.7% carbon by mass. Calculate its empirical formula.", 2,
            ["C: 85.7 / 12.0 = 7.14; H: 14.3 / 1.0 = 14.3", "ratio 1 : 2 so {CH2}"], d=2, answer="CH2", unit=""),
          P("The hydrocarbon has <i>M</i>_r = 70.0 and decolourises bromine water. Give its molecular formula and the name of one possible straight-chain structure.", 2,
            ["{C5H10}", "pent-1-ene / pent-2-ene"], d=2),
          P("Give the IUPAC name of {CH3CH(CH3)CH2CH2CH3}.", 1, ["2-methylpentane"], d=1),
          P("Explain what is meant by a homologous series.", 2, ["same functional group / same general formula", "each member differs by {CH2}"], d=1),
      ]),
    # ------------------------------------------------------------------ 4.1.2 alkanes
    Q("412-05", "alkanes", title="Shapes and bonding in alkanes",
      parts=[
          P("State the shape around each carbon atom in an alkane and the bond angle.", 2, ["tetrahedral", "109.5°"], d=1),
          P("Explain why branched alkanes have lower boiling points than their straight-chain isomers.", 2,
            ["fewer points of contact / less surface contact between molecules", "weaker London forces"], d=2),
          P("Write an equation for the incomplete combustion of octane forming carbon monoxide.", 1, ["{C8H18} + 8.5{O2} → 8CO + 9{H2O}", "ALLOW multiples"], d=2),
          P("Explain why carbon monoxide is toxic.", 1, ["binds to haemoglobin / reduces oxygen carried in blood"], d=1),
      ]),
    # ------------------------------------------------------------------ 4.2.1 alcohols
    Q("421-04", "alcohols", title="Classifying and oxidising alcohols",
      parts=[
          P("Classify butan-1-ol, butan-2-ol and 2-methylpropan-2-ol as primary, secondary or tertiary.", 2,
            ["butan-1-ol primary AND butan-2-ol secondary", "2-methylpropan-2-ol tertiary"], d=1),
          P("Butan-2-ol was heated under reflux with acidified potassium dichromate(VI). Give the colour change and the name of the organic product.", 2,
            ["orange to green", "butanone"], d=1),
          P("Explain why distillation, not reflux, is used to obtain an aldehyde from a primary alcohol.", 2,
            ["aldehyde removed as it forms / distilled off", "so not further oxidised to carboxylic acid"], d=2),
          P("Write an equation for the oxidation of butan-1-ol to butanoic acid. Use [O] for the oxidising agent.", 1,
            ["{CH3CH2CH2CH2OH} + 2[O] → {CH3CH2CH2COOH} + {H2O}"], d=2),
      ]),
    # ------------------------------------------------------------------ 4.2.2 haloalkanes
    Q("422-04", "haloalkanes", title="Hydrolysis by water and silver nitrate",
      intro="A student compared the rates of hydrolysis of 1-chlorobutane, 1-bromobutane and 1-iodobutane by adding each to aqueous silver nitrate in ethanol at 50 °C.",
      parts=[
          P("State what the student would see and the order in which the precipitates form.", 2,
            ["precipitates: white (AgCl), cream (AgBr), yellow (AgI)", "iodo forms first, then bromo, then chloro"], d=2),
          P("Explain the order of reactivity.", 2, ["C–I bond is the weakest / lowest bond enthalpy", "so broken most easily"], d=2),
          P("Explain why ethanol is used as a solvent.", 1, ["haloalkanes are insoluble in water / ethanol allows both to mix"], d=2),
          P("Outline the mechanism for the hydrolysis of 1-bromobutane by hydroxide ions.", 3,
            ["curly arrow from lone pair on {OH^-} to C (δ+)", "curly arrow from C–Br bond to Br", "products: butan-1-ol AND {Br^-}"], d=3, draw=6),
      ]),
    # ------------------------------------------------------------------ 4.2.3 organic synthesis
    Q("423-03", "organic-synthesis-4", title="Distillation and reflux",
      parts=[
          P("Explain why a reaction mixture is heated under reflux.", 2,
            ["vapours condense and return to the flask", "allows heating for a long time without losing volatile reactants / products"], d=1),
          P("After a preparation, the organic layer was shaken with sodium hydrogencarbonate solution in a separating funnel. Explain why.", 2,
            ["to remove (neutralise) acid impurities", "release pressure / {CO2} produced"], d=2),
          P("State the purpose of adding anhydrous magnesium sulfate to the organic product.", 1, ["drying agent / removes water"], d=1),
          P("Describe how the student would know when the product was pure after redistillation.", 1, ["distils at / has a sharp boiling point matching the data book value"], d=2),
      ]),
    Q("423-04", "organic-synthesis-4", title="Two-step routes from alkenes",
      parts=[
          P("Suggest a two-step synthesis of propan-2-ol from propane. Give the reagents and conditions for each step and name the intermediate.", 4,
            ["step 1: bromine / {Br2}", "UV light", "intermediate: 2-bromopropane", "step 2: NaOH(aq) AND heat under reflux",
             "ALLOW mixture of 1- and 2-bromopropane forms in step 1 (must be separated)"], d=3),
          P("Give the reagents and conditions to convert propan-2-ol into propene.", 2, ["conc. {H2SO4} / {H3PO4}", "heat"], d=2),
          P("Name the type of reaction in the conversion of propan-2-ol into propene.", 1, ["elimination / dehydration"], d=1),
      ]),
    # ------------------------------------------------------------------ 3.1.4 qualitative analysis (transition metals, Module 5)
]
