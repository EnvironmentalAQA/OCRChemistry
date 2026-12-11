"""In-depth notes, modules 1–4: fuller explanations, multi-step reasoning and a model extended answer per topic."""
from gen.model import Note


def D(topic, depth, ex=()):
    return Note(topic, [("In depth", depth)], examples=list(ex))


NOTES = [
    D("practical-skills", [
        "Planning: state the hypothesis, identify variables, choose apparatus with suitable resolution, describe a risk assessment (hazard, risk, control measure) and how results will be processed.",
        "Common apparatus: volumetric flask (±0.2 cm^3 for 250 cm^3) for standard solutions; pipette (±0.06 cm^3 for 25 cm^3) for aliquots; burette for titrations; gas syringe (±0.5 cm^3) for gas volumes; water bath for constant temperature.",
        "Making a standard solution: weigh the solid by difference, dissolve in a beaker of distilled water, transfer to a volumetric flask with rinsings, make up to the mark (bottom of meniscus at eye level), invert to mix.",
        "Evaluation: identify the largest source of uncertainty and suggest a specific improvement; comment on whether the conclusion is valid by comparing with a data book value (percentage error).",
    ], [("Describe how to prepare 250.0 cm^3 of a 0.100 mol dm^-3 solution of {Na2CO3} (6)", [
        "Mass needed = 0.100 × 0.2500 × 106.0 = 2.65 g.",
        "Weigh the weighing bottle with solid, tip into a beaker, reweigh the bottle – mass by difference.",
        "Dissolve in about 100 cm^3 of distilled water, stirring with a glass rod.",
        "Transfer to a 250.0 cm^3 volumetric flask using a funnel; rinse the beaker, rod and funnel into the flask.",
        "Add distilled water until the bottom of the meniscus is on the mark at eye level, adding the last drops with a dropping pipette.",
        "Stopper and invert several times to mix.",
    ])]),
    D("atomic-structure", [
        "Isotopes: atoms of the same element with different numbers of neutrons; same chemical properties (same electron configuration) but different physical properties (mass, density).",
        "Relative atomic mass (Ar): weighted mean mass of an atom compared with 1/12 of the mass of an atom of carbon-12. Relative isotopic mass: mass of an atom of an isotope compared with 1/12 of carbon-12.",
        "Mass spectrometry: the spectrum gives the abundance of each isotope; Ar = Σ(isotopic mass × abundance)/Σ abundance.",
    ], [("A sample of chlorine is 75.8% chlorine-35 and 24.2% chlorine-37. Calculate Ar (2)", [
        "Ar = (35 × 75.8 + 37 × 24.2)/100.",
        "= 35.5 (to 3 s.f.).",
    ])]),
    D("formulae-equations", [
        "Learn ion charges: {NO3^-}, {SO4^2-}, {CO3^2-}, {NH4^+}, {OH^-}, {PO4^3-}, {HCO3^-}.",
        "Ionic equations: write the full equation, split soluble ionic compounds into ions, cancel spectator ions – e.g. neutralisation {H^+} + {OH^-} → {H2O}.",
        "State symbols are expected in many equations; precipitation reactions especially.",
    ], []),
    D("amount-of-substance", [
        "n = m/M; n = c × V (V in dm^3); for gases n = V/24.0 (dm^3 at RTP) or pV = nRT (p in Pa, V in m^3, T in K).",
        "Empirical formula: the simplest whole-number ratio; molecular formula is a multiple of it.",
        "Water of crystallisation: heat to constant mass; mass lost = water; find the ratio of moles of water to moles of anhydrous salt.",
        "Percentage yield = actual/theoretical × 100; atom economy = Mr of desired product/total Mr of all products × 100 – high atom economy means less waste and is more sustainable.",
    ], [("2.50 g of hydrated {CuSO4} gives 1.60 g of anhydrous {CuSO4}. Find x in {CuSO4}·x{H2O} (3)", [
        "Moles {CuSO4} = 1.60/159.6 = 0.0100.",
        "Moles {H2O} = 0.90/18.0 = 0.0500.",
        "Ratio 1 : 5, so x = 5.",
    ])]),
    D("acids", [
        "Acids release {H^+} ions in aqueous solution; strong acids fully dissociate (HCl, {HNO3}, {H2SO4}), weak acids partially dissociate ({CH3COOH}).",
        "Bases neutralise acids; alkalis are soluble bases releasing {OH^-} ions.",
        "Titration: rinse the burette with the solution it will contain, remove the funnel, fill below zero, record initial and final readings to 2 d.p., swirl, add dropwise near the end point, repeat for concordant titres.",
    ], []),
    D("redox", [
        "Oxidation number rules: element 0; oxygen usually −2 (−1 in peroxides); hydrogen +1 (−1 in metal hydrides); sum equals overall charge.",
        "Oxidation is loss of electrons or increase in oxidation number; reduction is gain of electrons or decrease in oxidation number.",
        "Roman numerals in names: iron(III) chloride, {Fe^3+}.",
    ], []),
    D("electron-structure", [
        "Shells, subshells (s, p, d, f) and orbitals (each holds 2 electrons of opposite spin). Order of filling: 1s 2s 2p 3s 3p 4s 3d 4p.",
        "Exceptions: chromium [Ar]3d^5 4s^1 and copper [Ar]3d^10 4s^1. Transition metal ions lose 4s electrons first.",
    ], []),
    D("bonding-structure", [
        "Ionic bonding: electrostatic attraction between oppositely charged ions in a giant lattice; high melting points; conduct when molten or dissolved.",
        "Covalent bonding: shared pair of electrons; dative bonds (both electrons from one atom, e.g. {NH4^+}).",
        "Shapes (electron-pair repulsion theory): 2 pairs linear 180°, 3 trigonal planar 120°, 4 tetrahedral 109.5°, 5 trigonal bipyramidal 90°/120°, 6 octahedral 90°. Each lone pair reduces the angle by about 2.5° ({NH3} 107°, {H2O} 104.5°) because lone pairs repel more than bonding pairs.",
        "Electronegativity and polarity; intermolecular forces: London forces (induced dipoles), permanent dipole–dipole, hydrogen bonding (N–H, O–H, F–H with a lone pair).",
        "Anomalous properties of water: ice less dense than liquid water (open lattice held by hydrogen bonds), relatively high melting and boiling points.",
    ], [("Explain why the boiling point of {H2O} is higher than that of {H2S} (4)", [
        "{H2O} has hydrogen bonds between molecules because O is highly electronegative and has lone pairs.",
        "{H2S} has only permanent dipole–dipole and London forces, as S is less electronegative.",
        "Hydrogen bonds are stronger than these forces.",
        "More energy is needed to break the intermolecular forces in {H2O}.",
    ])]),
    D("periodicity", [
        "Ionisation energy trends: increases across a period (greater nuclear charge, similar shielding, smaller radius); decreases down a group (larger radius, more shielding).",
        "Dips: group 2 to 3 (electron removed from a higher-energy p subshell) and group 5 to 6 (paired electrons in a p orbital repel).",
        "Melting points across period 3: increase for metallic bonding (Na to Al), giant covalent Si highest, then low for simple molecular ({P4}, {S8}, {Cl2}, Ar).",
    ], [("Explain the trend in first ionisation energy across period 3 (4)", [
        "Nuclear charge increases.",
        "Electrons are added to the same shell, so shielding is similar.",
        "Atomic radius decreases, so attraction between nucleus and outer electron increases.",
        "Dips at Al (3p electron in higher energy subshell) and S (paired electron repulsion).",
    ])]),
    D("group-2", [
        "Reactivity increases down the group because ionisation energies decrease.",
        "Reactions with water: metal + water → hydroxide + hydrogen; with oxygen form oxides; oxides react with water to form alkaline solutions; solubility of hydroxides increases down the group.",
        "Uses: {Ca(OH)2} in agriculture to neutralise acid soils; {Mg(OH)2} and {CaCO3} as antacids.",
    ], []),
    D("halogens", [
        "Boiling points increase down the group (more electrons, stronger London forces). Reactivity decreases down the group (larger atomic radius, more shielding, less attraction for an electron).",
        "Displacement reactions: a more reactive halogen displaces a less reactive halide; colours in cyclohexane (chlorine pale green, bromine orange, iodine violet).",
        "Disproportionation: {Cl2} + {H2O} → HClO + HCl (water treatment); {Cl2} + 2NaOH → NaClO + NaCl + {H2O} (bleach).",
        "Benefits and risks of chlorine in water: kills bacteria; but toxic gas and chlorinated hydrocarbons may form.",
    ], []),
    D("qual-analysis-ions", [
        "Order of tests: carbonate (add dilute acid, bubble gas through limewater), sulfate (add {BaCl2} or {Ba(NO3)2}, white precipitate), halide (add {AgNO3}, then ammonia).",
        "Halide colours: AgCl white (dissolves in dilute {NH3}), AgBr cream (dissolves in conc. {NH3}), AgI yellow (insoluble).",
        "Ammonium test: warm with NaOH, gas turns damp red litmus blue.",
    ], []),
    D("enthalpy", [
        "Standard conditions: 100 kPa and a stated temperature (usually 298 K). Exothermic ΔH negative; endothermic ΔH positive.",
        "Calorimetry: q = mcΔT, ΔH = −q/n. Sources of error: heat loss, incomplete combustion, evaporation of fuel.",
        "Hess's law: the enthalpy change is independent of route. Use formation or combustion data cycles.",
        "Average bond enthalpies: ΔH = Σ(bonds broken) − Σ(bonds made); approximate because bond enthalpies are averages.",
    ], [("Explain why the experimental enthalpy of combustion of ethanol is less exothermic than the data-book value (3)", [
        "Heat is lost to the surroundings rather than the water.",
        "Incomplete combustion of ethanol.",
        "Evaporation of ethanol from the wick, non-standard conditions.",
    ])]),
    D("rates", [
        "Collision theory: particles must collide with energy at least equal to the activation energy and the correct orientation.",
        "Factors: concentration (more frequent collisions), temperature (more particles exceed Ea – Boltzmann distribution shift), catalysts (alternative route with lower Ea), surface area.",
        "Boltzmann distribution: no particles with zero energy; the curve does not touch the energy axis at high energies; area under curve = total number of particles.",
        "Homogeneous and heterogeneous catalysts; economic importance (lower temperatures, less energy, less fossil fuels).",
    ], [("Use the Boltzmann distribution to explain why increasing temperature increases rate (4)", [
        "The curve shifts to the right and the peak lowers.",
        "More particles have energy greater than or equal to Ea.",
        "Particles move faster so collide more frequently.",
        "So more successful collisions per second.",
    ])]),
    D("equilibrium", [
        "Dynamic equilibrium: forward and reverse rates equal; concentrations constant; closed system.",
        "Le Chatelier's principle: the position of equilibrium shifts to oppose a change in concentration, pressure or temperature.",
        "Catalysts do not change the position of equilibrium but speed up the rate at which it is reached.",
        "Kc expression; compromise conditions in industry (Haber process – about 450 °C, 200 atm, iron catalyst).",
    ], []),
    D("organic-basics", [
        "Homologous series, functional groups, nomenclature (IUPAC); general, structural, displayed and skeletal formulae.",
        "Structural isomerism; stereoisomerism (E/Z and cis/trans).",
        "Reaction types: addition, substitution, elimination; homolytic and heterolytic fission; curly arrows show the movement of electron pairs.",
    ], []),
    D("alkanes", [
        "Saturated hydrocarbons; sigma bonds; tetrahedral around each carbon (109.5°).",
        "Boiling points increase with chain length (more London forces); branched isomers have lower boiling points (less surface contact).",
        "Free-radical substitution: initiation (UV splits {Cl2} homolytically), propagation (two steps), termination; limitation – further substitution and a mixture of products.",
    ], [("Describe the mechanism for the reaction of methane with chlorine (5)", [
        "Initiation: {Cl2} → 2Cl• (UV light).",
        "Propagation: {CH4} + Cl• → •{CH3} + HCl.",
        "Propagation: •{CH3} + {Cl2} → {CH3}Cl + Cl•.",
        "Termination: two radicals combine (e.g. •{CH3} + Cl• → {CH3}Cl).",
        "Further substitution gives {CH2}{Cl2} etc.",
    ])]),
    D("alkenes", [
        "Pi bond from sideways overlap of p orbitals; restricted rotation gives E/Z isomerism.",
        "Electrophilic addition: with {Br2} (test – decolourises bromine water), HBr, steam (acid catalyst, makes alcohols), hydrogen (Ni catalyst).",
        "Markownikoff's rule: the major product forms from the more stable carbocation (tertiary > secondary > primary).",
        "Polymers: addition polymerisation; disposal problems; recycling, combustion for energy, feedstock recycling, biodegradable and photodegradable polymers.",
    ], [("Outline the mechanism for the reaction of propene with HBr (4)", [
        "The pi bond attracts the δ+ H of HBr; curly arrow from the double bond to H.",
        "The H–Br bond breaks heterolytically, forming {Br^-}.",
        "A secondary carbocation forms (more stable than primary).",
        "{Br^-} attacks the carbocation, giving 2-bromopropane as the major product.",
    ])]),
    D("alcohols", [
        "Primary, secondary, tertiary alcohols; hydrogen bonding gives higher boiling points and solubility in water.",
        "Oxidation with acidified {K2Cr2O7} (orange to green): primary → aldehyde (distil) → carboxylic acid (reflux); secondary → ketone; tertiary not oxidised.",
        "Elimination (dehydration) with acid catalyst → alkene; substitution with halide ions → haloalkane.",
    ], []),
    D("haloalkanes", [
        "Nucleophilic substitution with aqueous hydroxide (hydrolysis); rate depends on carbon–halogen bond enthalpy (C–I fastest).",
        "Experiment: hydrolysis with aqueous {AgNO3} in ethanol – precipitate forms fastest for iodoalkanes.",
        "CFCs and ozone depletion: C–Cl broken by UV to form Cl• radicals that catalyse the breakdown of ozone.",
    ], []),
    D("organic-synthesis-4", [
        "Practical techniques: reflux (heating without losing volatile components), distillation, separating funnel, drying with anhydrous salt, redistillation.",
        "Two-stage synthetic routes: identify functional groups and reactions to convert one to another.",
    ], []),
    D("ir-mass-spec", [
        "IR: bonds absorb at characteristic wavenumbers – O–H alcohol (3200–3600 cm^-1, broad), O–H acid (2500–3300, very broad), C=O (1630–1820), C–O (1000–1300).",
        "Mass spectrometry: the molecular ion peak (M+) gives the relative molecular mass; fragmentation patterns help identify the structure.",
        "IR used in breathalysers and monitoring pollutants.",
    ], []),
]
