"""Module 1.1 Practical skills assessed in a written examination (planning, implementing, analysis, evaluation)."""
from gen.model import Q, P, M, T, C

RATE = [(0.10, 1.2), (0.20, 2.4), (0.30, 3.0), (0.40, 4.8), (0.50, 6.0)]

QUESTIONS = [
    Q("110-01", "practical-skills", title="Uncertainties in a titration",
      intro="A student weighs 1.25 g of a solid acid by difference on a balance reading to ±0.005 g, dissolves it and makes it up to 250.0 cm^3 in a volumetric flask (±0.3 cm^3). "
            "The student pipettes 25.0 cm^3 (±0.06 cm^3) portions and titrates them. Each burette reading has an uncertainty of ±0.05 cm^3. The mean titre is 23.60 cm^3.",
      parts=[
          P("Calculate the percentage uncertainty in each of the following measurements.",
            subs=[
                P("the mass of the solid", 1, ["2 × 0.005 / 1.25 × 100 = 0.80%"], d=3, answer="0.80", unit="%"),
                P("the titre", 1, ["2 × 0.05 / 23.60 × 100 = 0.42%"], d=2, answer="0.42", unit="%"),
                P("the volume pipetted", 1, ["0.06/25.0 × 100 = 0.24%"], d=1, answer="0.24", unit="%"),
            ]),
          P("Which measurement contributes most to the uncertainty in the final concentration? Suggest how this uncertainty could be reduced.", 2,
            ["the mass (largest percentage uncertainty)", "use a larger mass (and a larger volumetric flask) OR a balance with greater resolution (e.g. ±0.0005 g)"], d=3),
          P("Explain why the student weighs the solid by difference.", 1, ["any solid left in the weighing bottle is accounted for / the mass transferred is measured accurately"], d=2),
          P("Explain what is meant by <b>concordant</b> titres.", 1, ["titres that agree within 0.10 cm^3"], d=1),
          P("The student records titres as 23.6, 23.55 and 23.60 cm^3. Comment on the way the results are recorded.", 1, ["inconsistent precision: all burette readings should be recorded to two decimal places (ending in 0 or 5)"], d=2),
      ]),
    Q("110-02", "practical-skills", title="Graphs, anomalies and gradients",
      intro="A student investigates how the initial rate of a reaction depends on the concentration of reactant <b>A</b>.",
      figs=[T(["[A] / mol dm^-3", "0.10", "0.20", "0.30", "0.40", "0.50"], [["Initial rate / 10^-4 mol dm^-3 s^-1", "1.2", "2.4", "3.0", "4.8", "6.0"]], caption="Table 2.1"),
            C("[A] / mol dm^-3", "Initial rate / 10^-4 mol dm^-3 s^-1", {"": []}, blank=True, xlim=(0, 0.55), ylim=(0, 7), caption="Figure 2.1")],
      parts=[
          P("Plot the results on <b>Figure 2.1</b> and draw a line of best fit.", 2, ["all points plotted correctly", "straight line through the origin, ignoring the point at 0.30"], d=1, draw=1),
          P("Identify the anomalous result. Suggest <b>one</b> possible cause.", 2, ["0.30 mol dm^-3 (rate 3.0)", "e.g. temperature lower / timing error / concentration made up incorrectly"], d=2),
          P("Use your graph to determine the order with respect to <b>A</b> and the rate constant. Give units.", 3,
            ["first order: straight line through the origin", "k = gradient = 1.2 × 10^-4/0.10 = 1.2 × 10^-3", "s^-1"], d=3, answer="1.2 × 10^-3 s^-1", unit=""),
          P("Suggest why the student should repeat each experiment.", 1, ["to identify anomalies / check repeatability and calculate a mean"], d=1),
      ]),
    Q("110-03", "practical-skills", title="Planning an indirect enthalpy determination (extended)",
      intro="The enthalpy change for the decomposition of magnesium carbonate cannot be measured directly.<br>{MgCO3}(s) -> MgO(s) + {CO2}(g)<br>"
            "It can be found using the reactions of magnesium carbonate and of magnesium oxide with excess dilute hydrochloric acid.",
      parts=[
          P("Plan an experiment to determine the enthalpy change of decomposition of magnesium carbonate. Include:<br>• the apparatus and measurements<br>• how the results are processed using a Hess cycle<br>"
            "• how errors would be minimised.", 6,
            ["<b>Procedure</b>: measure a known volume (e.g. 50 cm^3) of excess HCl (e.g. 2 mol dm^-3) into a polystyrene cup; record initial temperature; add a weighed mass (about 2–3 g) of {MgCO3}; stir; record maximum temperature",
             "repeat with a weighed mass of MgO",
             "<b>Processing</b>: q = mc∆T (m = mass of acid, c = 4.18); ∆H_1 = –q/n({MgCO3}), ∆H_2 = –q/n(MgO); cycle: ∆H_decomposition = ∆H_1 – ∆H_2",
             "equations: {MgCO3} + 2HCl -> {MgCl2} + {H2O} + {CO2}; MgO + 2HCl -> {MgCl2} + {H2O}",
             "<b>Accuracy</b>: lid / insulated cup; record temperature every 30 s and extrapolate the cooling line back to the time of mixing; weigh by difference; acid in excess; repeat for concordance"],
            lor=True, d=3,
            levels=["A full, workable method for both reactions with suitable quantities, correct processing via a Hess cycle, AND appropriate steps to reduce errors.",
                    "A workable method with some processing, or full processing with an incomplete method; some error reduction.", "Basic method for one reaction or an attempt at a cycle; limited detail."]),
      ]),
    Q("110-04", "practical-skills", title="Evaluating a gas-collection method",
      intro="A student finds the M_r of a metal carbonate by adding a weighed sample to excess hydrochloric acid and collecting the carbon dioxide over water in an upturned measuring cylinder.",
      parts=[
          P("Suggest why the volume of {CO2} collected is lower than expected.", 2, ["some {CO2} dissolves in the water", "some gas escapes before the bung is replaced"], d=2),
          P("Suggest <b>two</b> improvements to the method, giving a reason for each.", 2,
            ["collect in a gas syringe – {CO2} does not dissolve / more precise volume", "use a divided flask / tube inside flask so reactants mix after sealing – no gas lost", "measure mass loss on a balance instead"], d=2),
          P("State <b>one</b> variable that must be controlled when comparing different carbonates.", 1, ["temperature / pressure (as gas volume depends on them)", "ALLOW concentration and volume of acid (in excess)"], d=1),
          P("Explain the difference between the terms <b>accurate</b> and <b>precise</b> for repeated measurements.", 2,
            ["accurate: close to the true value", "precise: repeat results close to each other (small spread)"], d=1),
      ]),
]

MCQS = [
    M("110-M01", "practical-skills", "A 250 cm^3 volumetric flask has an uncertainty of ±0.3 cm^3. What is the percentage uncertainty?", ["0.012%", "0.12%", "0.3%", "1.2%"], "B", d=1, why="0.3/250 × 100 = 0.12%."),
    M("110-M02", "practical-skills", "Which piece of apparatus measures 23.45 cm^3 of a solution most accurately?", ["a 50 cm^3 measuring cylinder", "a 50 cm^3 burette", "a 25 cm^3 pipette", "a 100 cm^3 beaker"], "B", d=1,
      why="A burette delivers variable volumes to ±0.05 cm^3."),
    M("110-M03", "practical-skills", "A temperature rises from 21.0 °C to 34.5 °C using a thermometer reading to ±0.5 °C. What is the percentage uncertainty in the temperature rise?", ["1.5%", "3.7%", "7.4%", "13.5%"], "C", d=2,
      why="Two readings: ±1.0 °C on 13.5 °C = 7.4%."),
    M("110-M04", "practical-skills", "What is 0.004560 to two significant figures?", ["0.0045", "0.0046", "0.00456", "0.46"], "B", d=1, why="The first significant figure is 4; rounding 0.00456 gives 0.0046."),
    M("110-M05", "practical-skills", "Which statement(s) about a systematic error is/are correct?",
      statements=["It causes all readings to differ from the true value in the same direction.", "It cannot be reduced by repeating the experiment.", "It always makes readings too high."], answer="B", d=2,
      why="It may make readings consistently too high or consistently too low."),
    M("110-M06", "practical-skills", "Why should the bottom of the meniscus be read at eye level?", ["to avoid parallax error", "to reduce the random error of the balance", "to avoid contamination", "to read to more decimal places"], "A", d=1,
      why="Reading from above or below gives a false reading."),
    M("110-M07", "practical-skills", "A graph of volume of gas against time is curved. How is the rate at 30 s found?",
      ["divide the volume at 30 s by 30", "draw a tangent at 30 s and find its gradient", "find the area under the curve", "read the intercept"], "B", d=1, why="The rate at an instant is the gradient of the tangent."),
    M("110-M08", "practical-skills", "Which change would improve the precision of a series of titrations?",
      ["using a burette with a smaller uncertainty", "using a less concentrated indicator", "using a larger beaker", "rounding titres to one decimal place"], "A", d=2,
      why="Smaller measurement uncertainty gives less spread in the readings."),
]
