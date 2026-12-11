"""Top-up structured questions (added 2026-12-10) for the Module 5-6 topics with the fewest questions."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 5.2.2 entropy and free energy
    Q("522-03", "entropy-free-energy", title="Feasibility of making titanium",
      intro="Titanium(IV) chloride can be reduced by magnesium.<br>{TiCl4}(l) + 2Mg(s) → Ti(s) + 2{MgCl2}(s)   ∆<i>H</i> = –478 kJ mol<sup>–1</sup>",
      figs=[T(["Substance", "{TiCl4}(l)", "Mg(s)", "Ti(s)", "{MgCl2}(s)"], [["<i>S</i><sup>⦵</sup> / J K<sup>–1</sup> mol<sup>–1</sup>", "252", "33", "31", "90"]], caption="Table 1")],
      parts=[
          P("Calculate the entropy change, ∆<i>S</i>, for this reaction.", 2,
            ["∆<i>S</i> = (31 + 2 × 90) – (252 + 2 × 33)", "= –107 J K<sup>–1</sup> mol<sup>–1</sup>"], d=2, answer="–107", unit="J K<sup>–1</sup> mol<sup>–1</sup>"),
          P("Explain the sign of the entropy change.", 1, ["a liquid becomes solids / fewer ways of arranging particles / less disorder"], d=2),
          P("Calculate the temperature above which this reaction is no longer feasible.", 2,
            ["<i>T</i> = ∆<i>H</i> / ∆<i>S</i> = –478 / –0.107", "= 4467 K", "ALLOW 4470 K; ALLOW ECF from incorrect ∆S"], d=3, answer="4467", unit="K"),
          P("Suggest why the reaction may not take place at room temperature even though it is feasible.", 1, ["high activation energy / rate too slow"], d=3),
      ]),
    # ------------------------------------------------------------------ 5.3.2 qualitative analysis: transition metal ions
    Q("532-03", "qual-analysis-tm", title="Precipitates with hydroxide ions",
      parts=[
          P("Give the colour of the precipitate formed when NaOH(aq) is added to solutions containing {Cu^2+}, {Fe^2+}, {Fe^3+} and {Mn^2+}.", 4,
            ["{Cu^2+}: blue", "{Fe^2+}: green", "{Fe^3+}: orange-brown", "{Mn^2+}: light brown / pale brown"], d=1),
          P("Write the ionic equation, with state symbols, for the formation of the precipitate with {Fe^3+}.", 2,
            ["{Fe^3+}(aq) + 3{OH^-}(aq) → {Fe(OH)3}(s)", "state symbols"], d=2),
          P("The green precipitate formed from {Fe^2+} turns orange-brown on standing in air. Explain this observation.", 1,
            ["Fe(II) oxidised to Fe(III) by oxygen in the air"], d=2),
      ]),
    Q("532-04", "qual-analysis-tm", title="Ammonia and chromium(III)",
      parts=[
          P("Describe what is seen when aqueous ammonia is added dropwise until in excess to a solution containing {Cu^2+} ions.", 2,
            ["pale blue precipitate", "dissolves in excess forming a deep blue / dark blue solution"], d=2),
          P("Write the equation for the formation of the deep blue complex from the hexaaqua ion.", 1,
            ["{[Cu(H2O)6]^2+} + 4{NH3} → {[Cu(NH3)4(H2O)2]^2+} + 4{H2O}"], d=3),
          P("Excess NaOH(aq) is added to a solution of chromium(III) ions. Give the observations and the formula of the final complex ion.", 3,
            ["grey-green precipitate", "dissolves in excess to form a dark green solution", "{[Cr(OH)6]^3-}"], d=3),
      ]),
    # ------------------------------------------------------------------ 6.1.2 carbonyls
    Q("612-04", "carbonyls", title="2,4-DNP and Tollens' reagent",
      intro="Compound <b>A</b>, {C4H8O}, gives an orange precipitate with 2,4-dinitrophenylhydrazine but does not react with Tollens' reagent.",
      parts=[
          P("Identify the functional group shown by each test and name compound <b>A</b>.", 3,
            ["2,4-DNP: carbonyl group (aldehyde or ketone)", "no reaction with Tollens': not an aldehyde, so ketone", "butanone"], d=2),
          P("Explain how the orange precipitate could be used to confirm the identity of <b>A</b>.", 2,
            ["purify / recrystallise the precipitate and measure its melting point", "compare with known values (data book)"], d=2),
          P("Give the observation and the organic product when an isomer of <b>A</b>, butanal, is warmed with Tollens' reagent.", 2,
            ["silver mirror / silver precipitate", "butanoate ion / butanoic acid"], d=2),
      ]),
    # ------------------------------------------------------------------ 6.2.1 amines
    Q("621-03", "amines", title="Reducing nitroarenes and amine basicity",
      parts=[
          P("Phenylamine is made by reducing nitrobenzene. Give the reagents and write an equation using [H].", 2,
            ["Sn AND conc. HCl (then NaOH)", "{C6H5NO2} + 6[H] → {C6H5NH2} + 2{H2O}"], d=2),
          P("Explain why amines act as bases.", 1, ["lone pair on nitrogen accepts a proton / {H^+}"], d=1),
          P("Write an equation for the reaction of ethylamine with hydrochloric acid and name the product.", 2,
            ["{CH3CH2NH2} + HCl → {CH3CH2NH3^+} {Cl^-}", "ethylammonium chloride"], d=2),
          P("Give the reagent and conditions to prepare ethylamine from chloroethane and explain why the product may be impure.", 3,
            ["excess ammonia in ethanol", "heat (under pressure)", "further substitution gives secondary / tertiary amines (and quaternary salts)"], d=3),
      ]),
    # ------------------------------------------------------------------ 6.2.2 amino acids and chirality
    Q("622-03", "amino-acids-chirality", title="Glycine and serine",
      parts=[
          P("Serine has the structure {HOCH2CH(NH2)COOH}. Draw the 3D structures of the two optical isomers of serine.", 2,
            ["two tetrahedral structures with wedge / dash bonds", "mirror images of each other"], d=2, draw=6),
          P("Explain why glycine, {H2NCH2COOH}, does not have optical isomers.", 1, ["no chiral carbon / carbon has two H atoms (not four different groups)"], d=1),
          P("Draw the structure of the dipeptide Gly-Ser and circle the amide (peptide) link.", 2,
            ["H2NCH2CONHCH(CH2OH)COOH", "–CONH– identified"], d=3, draw=5),
          P("Give the structure of the species formed when serine is in a solution of low pH.", 1, ["{HOCH2CH(NH3^+)COOH}"], d=3),
      ]),
    # ------------------------------------------------------------------ 6.2.3 condensation polymers
    Q("623-03", "condensation-polymers", title="Nylon-6,6 and hydrolysis",
      intro="Nylon-6,6 is formed from 1,6-diaminohexane, {H2N(CH2)6NH2}, and hexanedioic acid, {HOOC(CH2)4COOH}.",
      parts=[
          P("Draw the repeat unit of nylon-6,6.", 2, ["–NH(CH2)6NHCO(CH2)4CO–", "amide link drawn correctly"], d=2, draw=4),
          P("Suggest a reagent that could be used instead of hexanedioic acid to make the polymerisation faster.", 1, ["hexanedioyl dichloride / {ClCO(CH2)4COCl}"], d=3),
          P("Give the products of hydrolysis of nylon-6,6 by hot aqueous sodium hydroxide.", 2,
            ["{H2N(CH2)6NH2}", "sodium hexanedioate / {NaOOC(CH2)4COONa}"], d=3),
          P("Explain why condensation polymers are biodegradable but addition polymers such as poly(propene) are not.", 2,
            ["condensation polymers have polar (ester / amide) bonds which can be hydrolysed", "addition polymers have non-polar C–C bonds / are unreactive"], d=2),
      ]),
    # ------------------------------------------------------------------ 6.2.4 carbon-carbon bond formation
    Q("624-03", "carbon-carbon", title="Hydrolysis and reduction of nitriles",
      parts=[
          P("Give the reagents and conditions to convert bromoethane into propanenitrile.", 2, ["KCN / NaCN", "in ethanol"], d=1),
          P("Propanenitrile can be converted into propanoic acid or propylamine. Give the reagents and conditions for each.", 3,
            ["propanoic acid: dilute HCl / acid", "heat / reflux", "propylamine: {H2} AND Ni catalyst / LiAlH4"], d=2),
          P("Explain why this route is useful in synthesis.", 1, ["increases the length of the carbon chain (by one carbon)"], d=1),
      ]),
    Q("624-04", "carbon-carbon", title="Friedel–Crafts alkylation",
      parts=[
          P("Benzene reacts with chloroethane in the presence of {AlCl3}. Name the product and the type of reaction.", 2,
            ["ethylbenzene", "(electrophilic) substitution / Friedel–Crafts alkylation"], d=2),
          P("Write an equation to show how the electrophile is formed.", 1, ["{CH3CH2Cl} + {AlCl3} → {CH3CH2^+} + {AlCl4^-}"], d=3),
          P("Outline the mechanism for the reaction of the electrophile with benzene.", 3,
            ["curly arrow from benzene ring (π electrons) to {CH3CH2^+}", "intermediate with broken delocalised ring and + charge",
             "curly arrow from C–H bond back into ring, forming ethylbenzene and {H^+}"], d=4, draw=6),
          P("Explain the role of {AlCl3} and how it is regenerated.", 2, ["halogen carrier / catalyst", "{H^+} + {AlCl4^-} → {AlCl3} + HCl"], d=3),
      ]),
    # ------------------------------------------------------------------ 6.3.1 chromatography and tests
    Q("631-04", "chromatography-tests", title="R<sub>f</sub> values and retention times",
      parts=[
          P("In a TLC experiment the solvent moved 8.0 cm and a spot moved 5.2 cm. Calculate the R<sub>f</sub> value.", 1, ["0.65"], d=1, answer="0.65", unit=""),
          P("Explain how the components of a mixture separate in thin-layer chromatography.", 2,
            ["components have different affinities for the stationary phase (adsorption)", "and different solubilities in the mobile phase, so move different distances"], d=2),
          P("Explain how gas chromatography can be used to find the percentage composition of a mixture.", 2,
            ["the area under each peak is proportional to the amount of that component", "compare each area with the total area"], d=2),
          P("A GC peak had the same retention time as an authentic sample of ethyl ethanoate. Explain why this does not prove the compound is ethyl ethanoate.", 1,
            ["other compounds may have the same retention time (under these conditions)"], d=3),
      ]),
]
