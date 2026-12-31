"""In-depth notes, modules 5–6."""
from bank.notes_y_m1_m4 import D

NOTES = [
    D("rates-quant", [
        "Rate equation: rate = k[A]ᵐ[B]ⁿ; orders found experimentally, not from the balanced equation. Overall order = m + n.",
        "Concentration–time graphs: zero order (straight line), first order (constant half-life). Rate–concentration graphs: zero order horizontal, first order straight line through origin, second order curve.",
        "Initial rates method: clock reactions (iodine clock) – rate ∝ 1/t.",
        "Rate-determining step: the slowest step; species in the rate equation appear in or before it.",
        "Arrhenius equation: k = A·exp(−Ea/RT); plot ln k against 1/T, gradient = −Ea/R.",
        "Units of k: work out by rearranging rate = k[A]ᵐ[B]ⁿ.",
    ], [("Explain how to determine the activation energy using the Arrhenius equation (4)", [
        "Measure the rate constant k at several temperatures.",
        "Plot ln k against 1/T (T in K).",
        "The gradient is −Ea/R.",
        "Ea = −gradient × 8.314 J mol^-1 K^-1.",
    ])]),
    D("equilibrium-quant", [
        "Kc from equilibrium concentrations; Kp from partial pressures (partial pressure = mole fraction × total pressure).",
        "Only temperature changes K; changes in concentration or pressure shift the position but K stays the same.",
        "Exothermic forward reaction: increasing temperature decreases K.",
    ], []),
    D("acids-buffers", [
        "Brønsted–Lowry acids donate protons; conjugate acid–base pairs.",
        "pH = −log[H^+]; for strong acids [H^+] = concentration; for weak acids Ka = [H^+]^2/[HA] (assumptions: [HA] at equilibrium ≈ initial; [H^+] from water negligible).",
        "Kw = [H^+][OH^-] = 1.00 × 10^-14 mol^2 dm^-6 at 298 K.",
        "Buffer: resists pH changes when small amounts of acid or alkali are added. Acidic buffer: weak acid and its conjugate base (salt). Added acid reacts with A^-; added alkali reacts with HA.",
        "Blood buffer: {H2CO3}/{HCO3^-} keeps pH about 7.4.",
        "pH titration curves and choosing indicators: the indicator's colour change range must lie within the vertical section of the curve.",
    ], [("Explain how a buffer of {CH3COOH} and {CH3COO^-} controls pH (4)", [
        "Added {H^+} reacts with {CH3COO^-} to form {CH3COOH}.",
        "Added {OH^-} reacts with {CH3COOH} (or {H^+}) to form {CH3COO^-} and water.",
        "Equilibrium {CH3COOH} ⇌ {H^+} + {CH3COO^-} shifts to oppose the change.",
        "The ratio [HA]/[A^-] changes very little, so pH stays nearly constant.",
    ])]),
    D("lattice-enthalpy", [
        "Lattice enthalpy: enthalpy change when one mole of an ionic solid forms from its gaseous ions (exothermic).",
        "Born–Haber cycles: atomisation, ionisation energies, electron affinities, formation enthalpy.",
        "Factors: ionic charge (larger charge – more exothermic) and ionic radius (smaller – more exothermic).",
        "Enthalpy of solution = −lattice enthalpy + Σ hydration enthalpies.",
    ], []),
    D("entropy-free-energy", [
        "Entropy (S): measure of dispersal of energy; increases solid → liquid → gas, and with more moles of gas.",
        "ΔS = ΣS(products) − ΣS(reactants). ΔG = ΔH − TΔS; feasible when ΔG ≤ 0.",
        "Limitations: a feasible reaction may be too slow (high activation energy) – kinetics vs thermodynamics.",
    ], []),
    D("redox-electrode", [
        "Redox titrations: manganate(VII) ({MnO4^-} is purple and self-indicating; added from the burette, the end point is colourless to pale pink) and iodine–thiosulfate (starch indicator; blue-black to colourless).",
        "Standard electrode potential: measured against the standard hydrogen electrode at 298 K, 100 kPa, 1 mol dm^-3.",
        "Cell potential = E(positive) − E(negative). More positive E – stronger oxidising agent.",
        "Limitations: predictions do not account for rate; non-standard conditions change E.",
        "Storage and fuel cells: hydrogen fuel cells produce only water; but hydrogen storage and production issues.",
    ], []),
    D("transition-elements", [
        "Transition elements form at least one ion with a partially filled d subshell; properties: variable oxidation states, coloured ions, catalysts, complex ions.",
        "Complex ions: ligands donate lone pairs (dative covalent); coordination number; shapes octahedral, tetrahedral, square planar.",
        "Stereoisomerism in complexes: cis/trans; optical isomerism in complexes with bidentate ligands; cis-platin in cancer treatment.",
        "Ligand substitution: {[Cu(H2O)6]^2+} with excess {NH3} gives deep blue {[Cu(NH3)4(H2O)2]^2+}; with conc. HCl gives yellow {[CuCl4]^2-}.",
        "Haemoglobin: oxygen binds to Fe(II); CO binds more strongly – carbon monoxide poisoning.",
    ], []),
    D("qual-analysis-tm", [
        "Precipitation with NaOH: {Cu^2+} pale blue, {Fe^2+} green (turns orange-brown in air), {Fe^3+} orange-brown, {Mn^2+} light brown, {Cr^3+} grey-green (dissolves in excess).",
    ], []),
    D("aromatic", [
        "Benzene: delocalised model – planar, bond lengths equal, enthalpy of hydrogenation less exothermic than predicted for Kekulé; does not decolourise bromine water.",
        "Electrophilic substitution: nitration (conc. {HNO3} + conc. {H2SO4} forms {NO2^+}), halogenation with a halogen carrier ({AlCl3}, {FeBr3}), Friedel–Crafts alkylation and acylation.",
        "Phenol: more reactive than benzene because a lone pair from O is partially delocalised into the ring, increasing electron density; reacts with bromine water without a catalyst.",
        "Directing effects: 2- and 4-directing groups (–OH, –{NH2}) and 3-directing groups (–{NO2}).",
    ], [("Explain why phenol reacts with bromine more readily than benzene (3)", [
        "A lone pair on the oxygen is partially delocalised into the ring.",
        "This increases the electron density of the ring.",
        "Bromine molecules are polarised more easily, so no halogen carrier is needed.",
    ])]),
    D("carbonyls", [
        "Oxidation of aldehydes to carboxylic acids with acidified dichromate; reduction with {NaBH4} to alcohols.",
        "Nucleophilic addition with HCN (from NaCN/{H^+}) forms hydroxynitriles – extends the carbon chain.",
        "Tests: 2,4-DNP (orange precipitate with carbonyls; melting point to identify), Tollens' reagent (silver mirror with aldehydes only).",
    ], []),
    D("carboxylic-esters", [
        "Carboxylic acids: weak acids; react with metals, carbonates, bases. Esterification with alcohol and acid catalyst; acid anhydrides give better yields.",
        "Hydrolysis of esters: acid (reversible) or alkaline (complete – gives carboxylate salt).",
        "Acyl chlorides: very reactive; react with water, alcohols, phenols, ammonia, amines.",
    ], []),
    D("amines", [
        "Amines act as bases (lone pair on N accepts a proton). Preparation: aliphatic amines from haloalkanes with ammonia; aromatic amines by reducing nitroarenes with Sn/conc. HCl.",
    ], []),
    D("amino-acids-chirality", [
        "Amino acids: general formula {RCH(NH2)COOH}; react with acids and bases; amides; optical isomers (chiral centre with four different groups).",
    ], []),
    D("condensation-polymers", [
        "Polyesters (from dicarboxylic acids and diols) and polyamides (from dicarboxylic acids and diamines); hydrolysis of polymers.",
    ], []),
    D("carbon-carbon", [
        "Extending carbon chains: nitriles from haloalkanes with KCN in ethanol; hydroxynitriles from carbonyls with HCN; Friedel–Crafts reactions.",
        "Nitrile reactions: reduction to amines; hydrolysis to carboxylic acids.",
    ], []),
    D("organic-synthesis-6", [
        "Organic solids: recrystallisation (dissolve in minimum hot solvent, cool, filter under reduced pressure, wash with cold solvent, dry); melting point tests purity.",
        "Multi-stage synthesis: identify functional group interconversions.",
    ], []),
    D("chromatography-tests", [
        "Thin-layer chromatography: Rf = distance moved by spot/distance moved by solvent; gas chromatography: retention times.",
        "Functional group tests: alkenes (bromine water), haloalkanes ({AgNO3}), carbonyls (2,4-DNP), aldehydes (Tollens'), carboxylic acids ({NaHCO3}), primary and secondary alcohols (acidified dichromate).",
    ], []),
    D("nmr-spectroscopy", [
        "Carbon-13 NMR: number of peaks = number of carbon environments; chemical shift identifies type.",
        "Proton NMR: number of peaks = number of proton environments; integration = ratio of protons; splitting (n + 1 rule) gives neighbouring protons.",
        "Solvents: {CDCl3}; TMS as the standard (0 ppm). O–H and N–H protons identified using {D2O} – the peak disappears.",
    ], []),
]
