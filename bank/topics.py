"""OCR A Level Chemistry A (H432) topic tree, straight from the specification
(version 3.1).  Every spec sub-section is one topic page.

Papers: H432/01 assesses modules 1, 2, 3 and 5; H432/02 modules 1, 2, 4 and 6;
H432/03 (Unified chemistry) all modules.

`kw` are (regex, weight) pairs used only to sort the real OCR questions into topics
(tools/classify in gen/pastidx.py); our own questions carry their topic explicitly.
"""

MODULES = [
    {"n": 1, "name": "Development of practical skills in chemistry", "short": "Practical skills", "papers": (1, 2, 3)},
    {"n": 2, "name": "Foundations in chemistry", "short": "Foundations", "papers": (1, 2, 3)},
    {"n": 3, "name": "Periodic table and energy", "short": "Periodic table & energy", "papers": (1, 3)},
    {"n": 4, "name": "Core organic chemistry", "short": "Core organic", "papers": (2, 3)},
    {"n": 5, "name": "Physical chemistry and transition elements", "short": "Physical & transition", "papers": (1, 3)},
    {"n": 6, "name": "Organic chemistry and analysis", "short": "Organic & analysis", "papers": (2, 3)},
]

PAPERS = {
    1: {"code": "H432/01", "name": "Periodic table, elements and physical chemistry", "marks": 100, "time": "2 hours 15 minutes",
        "minutes": 135, "modules": (1, 2, 3, 5)},
    2: {"code": "H432/02", "name": "Synthesis and analytical techniques", "marks": 100, "time": "2 hours 15 minutes",
        "minutes": 135, "modules": (1, 2, 4, 6)},
    3: {"code": "H432/03", "name": "Unified chemistry", "marks": 70, "time": "1 hour 30 minutes",
        "minutes": 90, "modules": (1, 2, 3, 4, 5, 6)},
}

# (code, slug, name, section heading, summary of the learning outcomes, keywords)
_T = [
    # ------------------------------------------------------------------ module 1
    ("1.1", "practical-skills", "Practical skills (planning, implementing, analysis, evaluation)", "1.1 Practical skills assessed in a written examination",
     "Experimental design and choice of apparatus; controlled variables; units and presentation of data; processing results; "
     "significant figures; plotting graphs, gradients and intercepts; evaluating results, anomalies, limitations; "
     "precision, accuracy, percentage uncertainty; improving procedures.",
     [(r"uncertaint", 4), (r"percentage error", 4), (r"anomal", 3), (r"improve(ment)? (to|the) (procedure|method|experiment)", 4),
      (r"burette|pipette|volumetric flask", 1), (r"precision|accura", 2), (r"suggest .*improvement", 3), (r"plot (a|the) graph", 2),
      (r"line of best fit", 2), (r"significant figures", 0.5), (r"control(led)? variable", 3), (r"systematic error|random error", 3),
      (r"draw .*tangent", 1), (r"water bath", 1), (r"reliab", 2), (r"concordant", 1), (r"meniscus", 2), (r"repeat(ed)? (the )?(experiment|titration|readings)", 1)]),
    # ------------------------------------------------------------------ module 2
    ("2.1.1", "atomic-structure", "Atomic structure and isotopes", "2.1 Atoms and reactions",
     "Isotopes; protons, neutrons and electrons in atoms and ions; relative isotopic mass and relative atomic mass (definitions); "
     "mass spectrometry for isotopic masses and abundances and A_r calculation; relative molecular and formula mass.",
     [(r"isotop", 4), (r"relative atomic mass", 3), (r"relative isotopic mass", 5), (r"abundance", 3), (r"neutrons?", 2),
      (r"mass spectrum of (an? )?(element|sample of)", 3), (r"protons?, neutrons", 3), (r"m/z .* isotope", 2)]),
    ("2.1.2", "formulae-equations", "Compounds, formulae and equations", "2.1 Atoms and reactions",
     "Formulae of ionic compounds from ionic charges; recall of NO3-, CO3 2-, SO4 2-, OH-, NH4+, Zn2+, Ag+; balanced full and ionic equations with state symbols, including unfamiliar reactions.",
     [(r"ionic equation", 2), (r"state symbols", 2), (r"formula of (the )?(ionic )?compound", 2), (r"balanced equation", 0.5)]),
    ("2.1.3", "amount-of-substance", "Amount of substance", "2.1 Atoms and reactions",
     "The mole, Avogadro constant, molar mass, molar gas volume; empirical and molecular formulae; hydrated salts and water of crystallisation; "
     "reacting masses, gas volumes and concentrations; ideal gas equation pV = nRT; percentage yield; atom economy and sustainability.",
     [(r"atom economy", 5), (r"percentage yield", 4), (r"pv ?= ?nrt|ideal gas", 5), (r"empirical formula", 4), (r"water of crystallisation|hydrated|anhydrous", 4),
      (r"avogadro", 3), (r"molar (gas )?volume", 2), (r"amount, in mol", 1), (r"molecular formula", 2), (r"number of (atoms|molecules|ions)", 2),
      (r"reacting mass", 2), (r"concentration, in g dm", 2), (r"how many (molecules|atoms|electrons|ions|hydrogen atoms|oxygen atoms|carbon atoms|water molecules)", 4), (r"number of (hydrogen |oxygen |carbon )?atoms", 4), (r"greatest number of", 3), (r"mass of (\d+ )?(one )?molecules?|molecule of a gas has a mass", 4), (r"what mass", 2), (r"measured at (rtp|room temperature)", 2), (r"what is the element", 3), (r"concentration of the resulting", 3), (r"volume of (hydrogen|gas|oxygen|nitrogen)", 2), (r"average atomic mass", 3)]),
    ("2.1.4", "acids", "Acids", "2.1 Atoms and reactions",
     "Common acids and alkalis; strong and weak acids by dissociation; neutralisation (carbonates, metal oxides, alkalis); standard solutions and acid-base titrations; structured and non-structured titration calculations.",
     [(r"standard solution", 4), (r"titration", 2), (r"neutralis", 1.5), (r"titre", 2), (r"strong acid|weak acid", 1), (r"alkali", 1), (r"\bsalt\b", 1)]),
    ("2.1.5", "redox", "Redox", "2.1 Atoms and reactions",
     "Oxidation number rules (including O in peroxides, H in metal hydrides); Roman numerals in names (e.g. chlorate(I)); oxidation and reduction as electron transfer and oxidation-number change; metals with acids; interpreting unfamiliar redox equations.",
     [(r"oxidation (number|state)", 4), (r"oxidised|reduced", 1.5), (r"redox", 1.5), (r"chlorate\(", 2), (r"electron (loss|gain)", 1)]),
    ("2.2.1", "electron-structure", "Electron structure", "2.2 Electrons, bonding and structure",
     "Shells, sub-shells and orbitals; shapes of s- and p-orbitals; filling order to 4p; 'electrons in boxes'; electron configurations of atoms to Z = 36 and of s- and p-block ions.",
     [(r"electron configuration", 4), (r"orbital", 2), (r"sub-?shell", 3), (r"1s ?2 ?2s", 3), (r"spin", 2), (r"electrons in boxes|box diagram", 4), (r"\b[spd]-block", 1), (r"unpaired electrons?", 4)]),
    ("2.2.2", "bonding-structure", "Bonding and structure", "2.2 Electrons, bonding and structure",
     "Ionic bonding and giant ionic lattices; covalent and dative covalent bonding, dot-and-cross diagrams; shapes and bond angles by electron-pair repulsion; "
     "electronegativity and bond polarity; polar molecules; induced and permanent dipole-dipole interactions; hydrogen bonding and the anomalous properties of water; simple molecular lattices and properties.",
     [(r"dot[- ]and[- ]cross", 5), (r"bond angle", 4), (r"shape of", 3), (r"electronegativ", 3), (r"hydrogen bond", 3), (r"boiling points? of", 1), (r"london forces|induced dipole", 3),
      (r"permanent dipole", 3), (r"polar\b|polarity", 2), (r"lone pair", 2), (r"dative|coordinate bond", 2), (r"pyramidal|tetrahedral|trigonal|octahedral|linear|non-linear", 2), (r"\bplanar\b", 2), (r"network of atoms", 2),
      (r"simple molecular", 3), (r"giant ionic", 3), (r"intermolecular", 2), (r"conduct", 1)]),
    # ------------------------------------------------------------------ module 3
    ("3.1.1", "periodicity", "Periodicity", "3.1 The periodic table",
     "Structure of the periodic table; s-, p-, d-blocks; first and successive ionisation energies and their trends across Periods 2-3 and down groups; "
     "metallic bonding; giant covalent lattices (diamond, graphite, graphene, silicon); melting point trends across Periods 2 and 3.",
     [(r"ionisation energ", 4), (r"successive ionisation", 4), (r"metallic bond", 4), (r"giant (metallic|covalent)", 4), (r"graphene|graphite|diamond", 3),
      (r"across period", 3), (r"melting point.*period|period.*melting point", 3), (r"periodicity", 4), (r"atomic radius", 2), (r"delocalised electrons", 1)]),
    ("3.1.2", "group-2", "Group 2", "3.1 The periodic table",
     "s2 configuration and formation of 2+ ions; reactivity Mg-Ba with oxygen, water and dilute acids; trend explained by first and second ionisation energies; "
     "Group 2 oxides with water and pH; uses of Group 2 compounds as bases (Ca(OH)2 for soils; Mg(OH)2, CaCO3 antacids).",
     [(r"group 2", 5), (r"magnesium|calcium|strontium|barium", 1.5), (r"antacid", 4), (r"acid soils?|agricultur", 2), (r"second ionisation", 2)]),
    ("3.1.3", "halogens", "The halogens", "3.1 The periodic table",
     "Diatomic halogens and boiling point trend; s2p5 and formation of 1- ions; reactivity trend from displacement reactions and colours; explanation in terms of attraction, radius and shielding; "
     "disproportionation (chlorine with water and with cold dilute NaOH); benefits and risks of chlorine in water treatment; halide tests with Ag+ and NH3.",
     [(r"halogen", 4), (r"chlorine|bromine|iodine", 1.5), (r"disproportionat", 4), (r"bleach", 3), (r"water treatment", 4), (r"displacement", 2),
      (r"silver nitrate|agno", 2), (r"cyclohexane", 1), (r"halide", 2)]),
    ("3.1.4", "qual-analysis-ions", "Qualitative analysis (anions and ammonium)", "3.1 The periodic table",
     "Test-tube tests for CO3 2- (H+), SO4 2- (Ba2+), halides (Ag+ then NH3) and NH4+ (warm NaOH, NH3 turns red litmus blue); the correct sequence carbonate - sulfate - halide.",
     [(r"\btests?\b", 1), (r"precipitate", 2), (r"effervescence|fizz", 2), (r"barium (chloride|nitrate)|ba ?2\+", 3), (r"limewater", 3), (r"litmus", 3), (r"ammonium", 2),
      (r"sequence of tests", 4), (r"identify the (ions?|anion|cation|salt)", 3)]),
    ("3.2.1", "enthalpy", "Enthalpy changes", "3.2 Physical chemistry",
     "Exothermic and endothermic; enthalpy profile diagrams and activation energy; standard conditions; enthalpy changes of reaction, formation, combustion, neutralisation (definitions); "
     "q = mcΔT experiments; average bond enthalpies; Hess' law cycles from combustion and formation data and unfamiliar cycles.",
     [(r"enthalpy change of (combustion|formation|neutralisation|reaction)", 4), (r"bond enthalp", 4), (r"hess", 5), (r"mc ?δ ?t|mc∆t|q ?= ?mc", 4), (r"specific heat", 3),
      (r"enthalpy profile", 3), (r"calorimet", 3), (r"exothermic|endothermic", 1.5), (r"temperature (rise|change|increase)", 1.5), (r"enthalpy cycle", 3)]),
    ("3.2.2", "rates", "Reaction rates", "3.2 Physical chemistry",
     "Collision theory (concentration, pressure); rate from gradients; catalysts and enthalpy profiles; homogeneous and heterogeneous catalysts and sustainability; "
     "measuring rates (mass, gas volume, time); Boltzmann distribution and the effect of temperature and catalysts.",
     [(r"boltzmann", 5), (r"collision", 2), (r"catalyst", 2), (r"heterogeneous|homogeneous", 2), (r"rate of reaction", 1.5), (r"activation energy", 1.5),
      (r"gas syringe", 2), (r"tangent", 1)]),
    ("3.2.3", "equilibrium", "Chemical equilibrium", "3.2 Physical chemistry",
     "Dynamic equilibrium; le Chatelier's principle for temperature, pressure and concentration; catalysts and equilibrium; investigating equilibrium shifts; "
     "compromise conditions in industry; Kc expressions and calculations from given concentrations; position of equilibrium from the magnitude of Kc.",
     [(r"le chatelier", 4), (r"dynamic equilibrium", 4), (r"position of equilibrium|equilibrium position|equilibrium shifts", 3), (r"compromise", 2), (r"\bkc\b|k\s?c\b", 2),
      (r"closed system", 2), (r"equilibrium", 1)]),
    # ------------------------------------------------------------------ module 4
    ("4.1.1", "organic-basics", "Basic concepts of organic chemistry", "4.1 Basic concepts and hydrocarbons",
     "IUPAC naming; general, structural, displayed and skeletal formulae; homologous series, functional groups, aliphatic/alicyclic/aromatic, saturated; structural isomers; "
     "homolytic and heterolytic fission; radicals; curly arrows.",
     [(r"systematic name", 2), (r"iupac", 2), (r"skeletal formula", 1), (r"structural isomer", 4), (r"homologous series", 4), (r"general formula", 3),
      (r"homolytic|heterolytic", 4), (r"displayed formula", 1.5), (r"functional group", 1), (r"alicyclic|aliphatic", 3), (r"name of the compound", 3), (r"(un)?saturated", 1.5), (r"curly arrow", 1), (r"mechanism", 0.5)]),
    ("4.1.2", "alkanes", "Alkanes", "4.1 Basic concepts and hydrocarbons",
     "σ-bonds and free rotation; tetrahedral shape; boiling points with chain length and branching; low reactivity; complete and incomplete combustion; "
     "radical substitution with Cl2/Br2 in UV (initiation, propagation, termination) and its limitations.",
     [(r"alkane", 3), (r"radical substitution", 5), (r"initiation|propagation|termination", 4), (r"uv (light|radiation)", 2), (r"incomplete combustion", 3),
      (r"branch", 2), (r"σ-bond|sigma", 1), (r"hydrocarbon", 1.5)]),
    ("4.1.3", "alkenes", "Alkenes", "4.1 Basic concepts and hydrocarbons",
     "π-bond and restricted rotation; trigonal planar shape; E/Z and cis-trans isomerism with CIP rules; addition of H2, halogens, HX and steam; bromine test; "
     "electrophiles and electrophilic addition mechanism; Markownikoff's rule; addition polymers, repeat units; waste polymers; biodegradable and photodegradable polymers.",
     [(r"alkene", 3), (r"electrophilic addition", 5), (r"markownikoff|markovnikov", 5), (r"e/z|e ?/ ?z|stereoisomer|cis|trans", 3), (r"π-bond|pi-bond|π bond", 3),
      (r"addition polymer", 4), (r"repeat unit", 2), (r"carbocation", 3), (r"biodegradable|photodegradable", 4), (r"pvc|waste polymer", 3), (r"cahn", 4),
      (r"bromine water", 2), (r"decolouris", 2), (r"[ez] ?-isomer", 4), (r"-bonds and -bonds|σ ?-bond and π", 3), (r"poly\(", 3), (r"ethene and bromine|reacts with br", 3)]),
    ("4.2.1", "alcohols", "Alcohols", "4.2 Alcohols, haloalkanes and analysis",
     "Polarity, hydrogen bonding, solubility and volatility; primary/secondary/tertiary; combustion; oxidation with acidified dichromate to aldehydes, acids and ketones (distil vs reflux); "
     "dehydration to alkenes; substitution with NaBr/H2SO4 to haloalkanes.",
     [(r"alcohol", 3), (r"dichromate", 3), (r"(primary|secondary|tertiary) alcohol", 4), (r"dehydrat", 3), (r"\bol\b|-ol\b|an-\d-ol|anol\b", 1.5), (r"reflux", 1), (r"distil", 1), (r"acid catalyst", 1.5), (r"lactic acid", 1)]),
    ("4.2.2", "haloalkanes", "Haloalkanes", "4.2 Alcohols, haloalkanes and analysis",
     "Hydrolysis by aqueous alkali and by water with AgNO3/ethanol (comparing C-X rates); nucleophiles; SN mechanism for primary haloalkanes; rate trend from C-X bond enthalpy; "
     "CFCs, halogen radicals and catalysed ozone depletion (including NO radicals).",
     [(r"haloalkane|bromoalkane|chloroalkane|iodoalkane", 4), (r"nucleophilic substitution", 4), (r"nucleophile", 2), (r"cfc|chlorofluorocarbon", 5), (r"ozone", 4),
      (r"hydrolysis of", 1), (r"c[–-](cl|br|i|f) bond", 3), (r"bromo|chloro|iodo", 1)]),
    ("4.2.3", "organic-synthesis-4", "Organic synthesis (practical and two-stage routes)", "4.2 Alcohols, haloalkanes and analysis",
     "Quickfit apparatus for distillation and reflux; preparing and purifying an organic liquid (separating funnel, drying with anhydrous salt, redistillation); "
     "identifying functional groups in multifunctional molecules; two-stage synthetic routes.",
     [(r"separating funnel", 5), (r"anhydrous (magnesium sulfate|calcium chloride|mgso|cacl)", 4), (r"drying agent|dried", 2), (r"quickfit", 4), (r"redistil", 4),
      (r"reflux", 2), (r"distillation", 2), (r"two-stage|two stage|synthetic route|synthesis of", 2), (r"organic layer|aqueous layer", 3)]),
    ("4.2.4", "ir-mass-spec", "Analytical techniques (IR and mass spectrometry)", "4.2 Alcohols, haloalkanes and analysis",
     "IR absorption by bonds; greenhouse gases and global warming; identifying O-H, C=O and broad acid O-H; interpreting IR spectra; IR for pollution monitoring and breathalysers; "
     "molecular ion peak and M+1; fragmentation; combining elemental analysis, MS and IR.",
     [(r"infrared|\bir\b", 4), (r"wavenumber", 4), (r"molecular ion", 4), (r"fragment", 3), (r"mass spectr", 2), (r"m/z", 2), (r"breathalyser", 5),
      (r"greenhouse|global warming", 3), (r"m ?\+ ?1", 3)]),
    # ------------------------------------------------------------------ module 5
    ("5.1.1", "rates-quant", "How fast? (rate equations and kinetics)", "5.1 Rates, equilibrium and pH",
     "Orders, rate equations rate = k[A]^m[B]^n, rate constants and units; concentration-time and rate-concentration graphs; half-life and k = ln2/t½; "
     "initial rates, clock reactions, continuous monitoring and colorimetry; rate-determining step and mechanisms; Arrhenius equation and ln k against 1/T.",
     [(r"rate constant", 4), (r"rate equation", 5), (r"order with respect", 5), (r"half-life|half life", 3), (r"rate-determining|rate determining", 5), (r"arrhenius", 5),
      (r"initial rate", 4), (r"clock reaction", 4), (r"colorimet", 4), (r"rate of this reaction to be followed|followed over time", 4), (r"ln ?k", 4), (r"zero order|first order|second order", 4), (r"overall order", 4),
      (r"pre-exponential", 5), (r"1 ?/ ?t", 1)]),
    ("5.1.2", "equilibrium-quant", "How far? (Kc and Kp)", "5.1 Rates, equilibrium and pH",
     "Mole fraction and partial pressure; equilibrium amounts; Kc and Kp for homogeneous and heterogeneous equilibria, with units; effect of temperature on K; "
     "K unchanged by concentration, pressure and catalyst; how K controls the position of equilibrium.",
     [(r"\bkp\b|k\s?p\b", 5), (r"partial pressure", 5), (r"mole fraction", 5), (r"\bkc\b|k\s?c\b", 3), (r"equilibrium constant", 4), (r"units of k", 2),
      (r"equilibrium mixture", 2), (r"at equilibrium", 1)]),
    ("5.1.3", "acids-buffers", "Acids, bases and buffers", "5.1 Rates, equilibrium and pH",
     "Brønsted-Lowry acids and bases, conjugate pairs, mono-/di-/tribasic; Ka and pKa; pH = -log[H+]; Kw; pH of strong acids and bases and weak acids (approximations and their limits); "
     "buffers: formation, action, pH calculations, blood (H2CO3/HCO3-); titration curves and indicators; using a pH meter.",
     [(r"\bph\b", 3), (r"buffer", 5), (r"\bka\b|k\s?a\b|pka", 4), (r"\bkw\b|k\s?w\b|ionic product", 4), (r"conjugate", 4), (r"br[øo]nsted", 4), (r"indicator", 3),
      (r"titration curve|ph curve", 5), (r"equivalence point", 3), (r"weak acid", 2), (r"dibasic|tribasic|monobasic", 3), (r"ph meter", 2), (r"blood", 2), (r"percentage dissociation", 5)]),
    ("5.2.1", "lattice-enthalpy", "Lattice enthalpy", "5.2 Energy",
     "Lattice enthalpy (definition) as ionic bond strength; Born-Haber cycles with formation, ionisation, atomisation and electron affinity; enthalpy changes of solution and hydration (definitions) and cycles; "
     "effect of ionic charge and radius on lattice and hydration enthalpies.",
     [(r"lattice enthalp", 5), (r"born[–-]haber", 5), (r"electron affinity", 4), (r"atomisation", 4), (r"hydration", 4), (r"enthalpy change of solution", 5),
      (r"ionic radius|ionic radii|charge density", 3), (r"into (its )?gaseous ions", 5)]),
    ("5.2.2", "entropy-free-energy", "Enthalpy and entropy", "5.2 Energy",
     "Entropy as dispersal of energy; entropy of solids, liquids, gases and changes in gas moles; ΔS calculations; feasibility from ΔH and TΔS; ΔG = ΔH - TΔS; "
     "minimum temperature for feasibility; limitations (kinetics).",
     [(r"entropy", 5), (r"free[- ]energy", 5), (r"δ ?g|∆ ?g\b|gibbs", 4), (r"feasib", 3), (r"δ ?s|∆ ?s\b", 3), (r"j k", 1), (r"signs of h and s|h and s\?", 4)]),
    ("5.2.3", "redox-electrode", "Redox and electrode potentials", "5.2 Energy",
     "Oxidising and reducing agents; half-equations; redox titrations (Fe2+/MnO4-, I2/S2O3 2-) including non-structured; standard electrode potentials and the hydrogen electrode; "
     "measuring cell potentials (Pt electrodes); E°cell; feasibility and its limitations; storage and fuel cells.",
     [(r"electrode potential", 5), (r"e ?ө|e\s?o\s?cell|standard cell potential|cell potential", 5), (r"half[- ]cell", 4), (r"hydrogen electrode", 5), (r"salt bridge", 5),
      (r"fuel cell", 5), (r"storage cell|lithium[- ]ion|battery", 3), (r"thiosulfate", 4), (r"manganate\(vii\)|permanganate|mno ?4", 4), (r"half[- ]equation", 3),
      (r"oxidising agent|reducing agent", 3), (r"redox titration", 5), (r"platinum", 2)]),
    ("5.3.1", "transition-elements", "Transition elements", "5.3 Transition elements",
     "Electron configurations Sc-Zn; Ti-Cu as transition elements; variable oxidation states, coloured ions, catalysis; ligands (including bidentate), complex ions, coordination number, shapes; "
     "cis-trans and optical isomerism in complexes; cisplatin; ligand substitution (Cu with NH3 and Cl-, Cr with NH3); haemoglobin, O2 and CO; precipitation with NaOH and NH3; "
     "redox interconversions (Fe2+/Fe3+, Cr3+/Cr2O7 2-, Cu2+/Cu+); unfamiliar reactions.",
     [(r"transition (element|metal)", 5), (r"ligand", 5), (r"complex ion|complex\b", 3), (r"coordination number", 5), (r"bidentate|monodentate|multidentate", 5),
      (r"cis[- ]?platin", 5), (r"haemoglobin", 5), (r"\[cu|\[fe|\[cr|\[co|\[ni|\[pt|\[mn", 3), (r"copper|iron\(|chromium|cobalt|nickel|manganese|vanadium|titanium", 1.5),
      (r"d-block|d sub-shell|3d", 2), (r"octahedral|square planar", 2), (r"optical isomer", 1), (r"stereoisomers", 2), (r"nch ch nh", 3), (r"prussian", 2)]),
    ("5.3.2", "qual-analysis-tm", "Qualitative analysis (transition-metal ions)", "5.3 Transition elements",
     "Test-tube identification of anions (CO3 2-, Cl-, Br-, I-, SO4 2-) and cations NH4+, Cu2+, Fe2+, Fe3+, Mn2+, Cr3+ using NaOH(aq) and NH3(aq).",
     [(r"(blue|green|orange|brown|grey-green|pale) precipitate", 4), (r"aqueous (sodium hydroxide|ammonia)", 2), (r"identify the (unknown|cation|ions)", 3),
      (r"excess (sodium hydroxide|naoh|ammonia|nh)", 3), (r"observation", 1)]),
    # ------------------------------------------------------------------ module 6
    ("6.1.1", "aromatic", "Aromatic compounds", "6.1 Aromatic compounds, carbonyls and acids",
     "Kekulé vs delocalised benzene and the evidence (bond lengths, hydrogenation enthalpy, resistance to reaction); naming aromatics; electrophilic substitution: nitration, halogenation, Friedel-Crafts alkylation and acylation; "
     "mechanisms (NO2+ formation); benzene vs alkene with bromine; phenol acidity, bromination and nitration; activation by OH; 2,4- and 3-directing groups.",
     [(r"benzene", 4), (r"kekul", 5), (r"phenol", 4), (r"electrophilic substitution", 5), (r"friedel", 4), (r"nitration|no ?2 ?\+|nitronium", 4), (r"halogen carrier", 5),
      (r"delocalis", 2), (r"aromatic", 2), (r"directing", 5), (r"arene", 3), (r"methylbenzene|nitrobenzene|bromobenzene", 3)]),
    ("6.1.2", "carbonyls", "Carbonyl compounds", "6.1 Aromatic compounds, carbonyls and acids",
     "Oxidation of aldehydes to carboxylic acids; nucleophilic addition with NaBH4 and HCN (NaCN/H+) and the mechanisms; 2,4-DNP test and melting points of derivatives; Tollens' reagent to distinguish aldehydes from ketones.",
     [(r"aldehyde", 3), (r"ketone", 3), (r"nucleophilic addition", 5), (r"nabh", 4), (r"tollens", 5), (r"2,4-?dnp|dinitrophenylhydrazine", 5), (r"hydroxynitrile", 4),
      (r"carbonyl", 3), (r"silver mirror", 4)]),
    ("6.1.3", "carboxylic-esters", "Carboxylic acids and esters", "6.1 Aromatic compounds, carbonyls and acids",
     "Solubility of carboxylic acids; reactions with metals and bases; esterification (acid + alcohol, anhydride + alcohol); acid and alkaline hydrolysis of esters; "
     "acyl chlorides from SOCl2 and their use to make esters (including phenyl esters), acids and amides.",
     [(r"ester", 4), (r"carboxylic acid", 3), (r"acyl chloride", 5), (r"socl", 5), (r"anhydride", 4), (r"esterification", 5), (r"carboxylate", 2), (r"-oate\b|oate\b", 2), (r"hydrolys", 1.5), (r"ethanoyl chloride|co ?c ?l\b", 3), (r"cooh", 1.5), (r"conh", 2)]),
    ("6.2.1", "amines", "Amines", "6.2 Nitrogen compounds, polymers and synthesis",
     "Basicity of amines (lone pair accepts a proton) and salts with acids; aliphatic amines from haloalkanes with excess ethanolic NH3; aromatic amines by reducing nitroarenes with Sn/conc. HCl.",
     [(r"amine", 4), (r"phenylamine", 4), (r"ethanolic ammonia", 5), (r"tin and (concentrated )?hydrochloric|sn ?/", 4), (r"nitrogen lone pair", 3), (r"ammonium salt", 2), (r"nh ?2\b", 1)]),
    ("6.2.2", "amino-acids-chirality", "Amino acids, amides and chirality", "6.2 Nitrogen compounds, polymers and synthesis",
     "α-amino acids RCH(NH2)COOH: reactions with alkalis, esterification, reaction with acids; primary and secondary amides; optical isomerism, chiral centres and 3-D diagrams.",
     [(r"amino acid", 5), (r"chiral", 5), (r"optical isomer", 5), (r"amide", 3), (r"enantiomer", 4), (r"non-superimposable", 5), (r"zwitterion", 3)]),
    ("6.2.3", "condensation-polymers", "Polyesters and polyamides", "6.2 Nitrogen compounds, polymers and synthesis",
     "Condensation polymerisation to polyesters and polyamides (from acids/acyl chlorides with diols/diamines); acid and base hydrolysis of polyesters and polyamides; predicting repeat units, monomers and polymerisation type.",
     [(r"condensation polymer", 5), (r"polyester", 5), (r"polyamide", 5), (r"repeat unit", 2), (r"monomer", 2), (r"diol|diamine|dicarboxylic", 3), (r"nylon|kevlar|pet\b|terylene|polylactic", 3)]),
    ("6.2.4", "carbon-carbon", "Carbon-carbon bond formation", "6.2 Nitrogen compounds, polymers and synthesis",
     "Extending carbon chains; nitriles from haloalkanes + CN-/ethanol (SN mechanism) and from carbonyls + HCN; reduction of nitriles to amines (H2/Ni) and acid hydrolysis to acids; Friedel-Crafts alkylation and acylation.",
     [(r"nitrile", 5), (r"cyanide|cn ?–|kcn|nacn", 4), (r"carbon chain", 3), (r"c[–-]c bond", 3), (r"hydroxynitrile", 2), (r"friedel", 2)]),
    ("6.2.5", "organic-synthesis-6", "Organic synthesis (organic solids and multi-stage routes)", "6.2 Nitrogen compounds, polymers and synthesis",
     "Preparing and purifying an organic solid: reflux, filtration under reduced pressure, recrystallisation, melting point; functional groups in multifunctional molecules; multi-stage synthetic routes.",
     [(r"recrystallis", 5), (r"melting point", 2), (r"reduced pressure|buchner|büchner", 5), (r"multi-stage|three-stage|synthetic route|reagents and conditions for each", 3), (r"flowchart|flow chart", 3),
      (r"purif", 2), (r"impurit", 2), (r"stage \d", 1)]),
    ("6.3.1", "chromatography-tests", "Chromatography and qualitative analysis", "6.3 Analysis",
     "TLC and R_f values; gas chromatography retention times, proportions and calibration curves; test-tube tests for alkenes, haloalkanes, phenols, carbonyls, aldehydes, primary/secondary alcohols and carboxylic acids.",
     [(r"chromatogra", 5), (r"\brf\b|r ?f value", 5), (r"retention time", 5), (r"calibration curve", 3), (r"stationary phase|mobile phase", 4), (r"thin[- ]layer|tlc", 5),
      (r"test(s)? (for|to (distinguish|identify))", 2)]),
    ("6.3.2", "nmr-spectroscopy", "Spectroscopy (NMR and combined techniques)", "6.3 Analysis",
     "13C NMR: number and types of carbon environment; 1H NMR: environments, chemical shifts, integration, n+1 splitting; predicting spectra; TMS, deuterated solvents, D2O exchange; "
     "deducing structures from elemental analysis, MS, IR and NMR combined.",
     [(r"nmr", 5), (r"chemical shift", 5), (r"environment", 3), (r"splitting|doublet|triplet|quartet|singlet|multiplet", 4), (r"integration|relative peak area", 3),
      (r"\btms\b|tetramethylsilane", 5), (r"d ?2 ?o|deuter", 4), (r"cdcl", 4), (r"δ ?/ ?ppm|ppm", 3)]),
]

TOPICS = []
for code, slug, name, section, summary, kw in _T:
    mod = int(code.split(".")[0])
    TOPICS.append({"code": code, "slug": slug, "name": name, "section": section, "summary": summary, "kw": kw,
                   "module": mod, "papers": next(m["papers"] for m in MODULES if m["n"] == mod)})

BY_SLUG = {t["slug"]: t for t in TOPICS}


def topic(slug):
    return BY_SLUG[slug]


def topics_for_paper(p):
    return [t for t in TOPICS if p in t["papers"]]
