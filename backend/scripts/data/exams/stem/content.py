"""JEE Main (PCM) and NEET (PCB) — NCERT-aligned medium banks."""

from __future__ import annotations

from data.exams.common.notes_builder import notes_from_specs
from data.exams.common.pack import card

S = "_subject_"


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def physics_cards() -> list[dict]:
    q: list[dict] = []
    T = "Mechanics"
    q += [
        _c(T, "easy", "SI unit of force is?", "Newton", "Joule", "Watt", "Pascal",
           "N = kg m s⁻²."),
        _c(T, "easy", "Newton's first law is law of?", "Inertia", "Universal gravitation", "Coulomb", "Snell",
           "Net force 0 ⇒ constant velocity."),
        _c(T, "medium", "Momentum p = ?", "mv", "½mv²", "ma", "F d",
           "Linear momentum."),
        _c(T, "medium", "Work by constant force is?", "F·s = Fs cosθ", "mv", "mgh only always", "qE only",
           "Dot product."),
        _c(T, "hard", "Moment of inertia of thin ring about central axis?", "MR²", "½MR²", "⅖MR²", "⅓ML²",
           "All mass at R."),
        _c(T, "easy", "g on Earth is about?", "9.8 m/s²", "3×10⁸", "6.67×10⁻¹¹", "1.6×10⁻¹⁹",
           "Acceleration due to gravity."),
        _c(T, "hard", "Escape speed from Earth surface ~?", "√(2GM/R)", "GM/R² only", "ωR", "√(GM/R) orbital LEO circular is √(GM/R)",
           "v_esc = √2 v_orb."),
        _c(T, "medium", "Kinetic energy = ?", "½mv²", "mv", "mg", "Fd/t always",
           "Translational KE."),
    ]
    T = "Waves Optics Heat"
    q += [
        _c(T, "easy", "Sound needs a?", "Material medium", "Vacuum", "Charge only", "Magnet only",
           "Mechanical wave."),
        _c(T, "easy", "v = fλ for?", "Waves", "Only DC circuits", "Only gravity", "Only chemistry",
           "Wave equation."),
        _c(T, "medium", "Snell's law?", "n1 sin i = n2 sin r", "F=ma", "PV=nRT", "E=mc²",
           "Refraction."),
        _c(T, "medium", "First law of thermodynamics?", "ΔU = Q − W (sign convention as used in the course)", "Entropy always decreases in isolated systems", "Carnot efficiency 100% always", "Heat is a state function",
           "Energy conservation for a system."),
        _c(T, "hard", "Young's double slit fringe width β = ?", "λD/d", "λd/D", "Dd/λ", "λ/D",
           "YDSE."),
        _c(T, "easy", "SI unit of temperature (absolute)?", "Kelvin", "Celsius only", "Fahrenheit", "Joule",
           "K."),
        _c(T, "hard", "Carnot efficiency is?", "1 − T2/T1 (Kelvin)", "T2/T1", "Always 100%", "Q2/Q1 with Celsius",
           "Reversible engines."),
        _c(T, "medium", "Convex lens in air is?", "Converging (usually)", "Always diverging", "Never forms image", "Only for sound",
           "Optics."),
    ]
    T = "Electricity Magnetism Modern"
    q += [
        _c(T, "easy", "Ohm's law?", "V = IR (ohmic)", "F=qE only", "P=mv", "τ=Iα",
           "Current vs voltage."),
        _c(T, "easy", "SI unit of current?", "Ampere", "Volt", "Ohm", "Coulomb (that's charge)",
           "A."),
        _c(T, "medium", "Coulomb's law force ∝ ?", "q1 q2 / r²", "r²", "only q1", "1/q",
           "Electrostatics."),
        _c(T, "medium", "Magnetic field around a long straight wire ∝ ?", "I/r", "I r", "r/I", "I²",
           "Biot–Savart / Ampère."),
        _c(T, "hard", "de Broglie λ = ?", "h/p", "hν", "mc²", "eV only",
           "Matter waves."),
        _c(T, "easy", "Photon energy E = ?", "hν", "½mv² only", "mgh", "IR",
           "Quantum."),
        _c(T, "hard", "Einstein photoelectric: Kmax = ?", "hν − φ", "hν + φ", "φ − hν always positive", "eV/d",
           "Work function φ."),
        _c(T, "medium", "Capacitance of parallel plate ∝ ?", "A/d", "d/A", "only d", "only ε0 without geometry",
           "C=ε0A/d."),
    ]
    return q


def chemistry_cards() -> list[dict]:
    q: list[dict] = []
    T = "Physical Chemistry"
    q += [
        _c(T, "easy", "Avogadro number is about?", "6.022×10²³", "3×10⁸", "9.8", "1.6×10⁻¹⁹",
           "Entities per mole."),
        _c(T, "easy", "pH of 10⁻³ M HCl (strong, 25°C) ≈ ?", "3", "11", "7", "1",
           "−log10 [H+]."),
        _c(T, "medium", "Ideal gas law?", "PV=nRT", "F=ma", "E=mc²", "V=IR",
           "Physical chem."),
        _c(T, "medium", "First order half-life is?", "0.693/k", "k/0.693", "1/k²", "Depends on [A]0 like second order",
           "Independent of [A]0."),
        _c(T, "hard", "ΔG < 0 means process is?", "Spontaneous (at const T,P)", "Always endothermic", "Impossible", "Equilibrium only",
           "Gibbs."),
        _c(T, "easy", "Molarity is moles of solute per?", "Litre of solution", "kg of solvent (that's molality)", "m³ of solute", "gram of solution always",
           "Concentration."),
        _c(T, "hard", "Buffer (acidic) is?", "Weak acid + its salt", "Strong acid only", "Only water", "Only NaOH",
           "Henderson–Hasselbalch."),
        _c(T, "medium", "Endothermic reaction has ΔH?", "Positive", "Zero always", "Negative", "Undefined",
           "Heat absorbed."),
    ]
    T = "Inorganic Chemistry"
    q += [
        _c(T, "easy", "Atomic number is?", "Protons", "Only neutrons", "Nucleons always as Z", "Electrons in ion always equal Z",
           "Z."),
        _c(T, "easy", "Most electronegative element?", "Fluorine", "Francium", "Helium as EN king in Pauling of F vs He", "Oxygen more than F",
           "Pauling."),
        _c(T, "medium", "Group 18 elements are?", "Noble gases", "Alkali metals", "Halogens", "Lanthanoids only",
           "He, Ne, Ar…"),
        _c(T, "medium", "Ionic bond typically between?", "Metal and non-metal (large ΔEN)", "Two identical non-metals always covalent wait that's covalent", "Only noble gases", "Only nuclei",
           "NaCl type."),
        _c(T, "hard", "d-block are?", "Transition elements (with caveats for Zn etc. as taught)", "Only s-block", "Only p-block", "Only noble gases",
           "JEE/NEET NCERT."),
        _c(T, "easy", "Water formula?", "H2O", "H2O2", "CO2", "NH3",
           "Hydride of oxygen."),
        _c(T, "hard", "Lanthanoid contraction affects?", "Size of post-lanthanoid 5d vs 4d", "Only pH of water", "Only radioactivity of U exclusively", "Only organic isomer count",
           "Inorganic classic."),
        _c(T, "medium", "Oxidation number of O in most compounds?", "−2", "+2 always", "0 always", "−1 always (that's peroxide often)",
           "Exceptions: peroxides, OF2."),
    ]
    T = "Organic Chemistry"
    q += [
        _c(T, "easy", "Tetravalency of carbon means?", "Four bonds typically", "Two bonds", "Six bonds", "Zero",
           "Catenation + tetrahedral."),
        _c(T, "easy", "Alkane general formula?", "CnH2n+2", "CnH2n", "CnH2n−2", "CnHn",
           "Saturated acyclic."),
        _c(T, "medium", "Isomers have?", "Same molecular formula, different structure/arrangement", "Always same physical properties", "Different molecular formulas", "Always same boiling point",
           "Structural/stereo."),
        _c(T, "medium", "Electrophile is?", "Electron-seeking (Lewis acid-like)", "Electron-rich only", "Always a base", "Always H2O",
           "Organic mechanism."),
        _c(T, "hard", "Markovnikov addition of HBr to propene gives mainly?", "2-bromopropane", "1-bromopropane as major always", "Benzene", "Ethane",
           "Unless peroxide (anti-Mark)."),
        _c(T, "easy", "Functional group of alcohols?", "−OH", "−CHO only", "−COOH only", "−NH2 only",
           "R−OH."),
        _c(T, "hard", "Aromaticity (Hückel) needs?", "Planar cyclic conjugated 4n+2 π electrons", "Any ring", "4n π always aromatic", "Only 3D cages",
           "Benzene 6π."),
        _c(T, "medium", "SN1 vs SN2: SN2 is?", "Bimolecular, backside, inversion", "Only carbocation racemisation", "Only 3° favoured as SN2", "Unimolecular always",
           "Mechanism."),
    ]
    return q


def math_cards() -> list[dict]:
    q: list[dict] = []
    T = "Algebra & Coordinate Geometry"
    q += [
        _c(T, "easy", "Roots of x²−5x+6=0?", "2 and 3", "1 and 5", "−2 and −3", "6 and 1",
           "JEE algebra."),
        _c(T, "easy", "Distance origin to (3,4)?", "5", "7", "12", "1",
           "3-4-5."),
        _c(T, "medium", "Slope of line through (0,0) and (2,4)?", "2", "½", "4", "0",
           "Δy/Δx."),
        _c(T, "medium", "AP nth term?", "a+(n−1)d", "ar^{n−1}", "n/2 [2a+(n−1)d] that's Sn", "a/n",
           "Sequence."),
        _c(T, "hard", "Sum of infinite GP |r|<1?", "a/(1−r)", "na", "a r^n", "∞ always",
           "JEE."),
        _c(T, "easy", "log10 1000 = ?", "3", "2", "4", "10",
           "10³."),
        _c(T, "hard", "Complex i² = ?", "−1", "1", "i", "0",
           "Argand."),
        _c(T, "medium", "Binomial C(n,0)=?", "1", "n", "0", "n!",
           "Combinatorics."),
    ]
    T = "Calculus & Vectors"
    q += [
        _c(T, "easy", "d/dx (sin x) = ?", "cos x", "−sin x", "tan x", "sec² x that's tan",
           "Standard."),
        _c(T, "easy", "∫ x dx = ?", "x²/2 + C", "x", "1/x", "ln x",
           "Power."),
        _c(T, "medium", "d/dx (e^x) = ?", "e^x", "x e^{x−1}", "1/e^x", "e",
           "Exponential."),
        _c(T, "medium", "Limit x→0 sin x / x = ?", "1", "0", "∞", "x",
           "Standard JEE."),
        _c(T, "hard", "If f'(x)=0 and f''(x)>0, typically?", "Local minimum", "Local maximum", "Discontinuity", "Inflection always",
           "Second derivative test."),
        _c(T, "easy", "i, j, k are?", "Unit vectors along axes", "Scalars", "Matrices", "Complex only",
           "3D."),
        _c(T, "hard", "a·b = ?", "|a||b|cosθ", "|a||b|sinθ that's |a×b|", "0 always", "a+b",
           "Dot."),
        _c(T, "medium", "Definite ∫_a^a f = ?", "0", "2f(a)", "∞", "f'(a)",
           "Same limits."),
    ]
    T = "Trigonometry Probability Statistics"
    q += [
        _c(T, "easy", "sin²θ + cos²θ = ?", "1", "0", "sin 2θ", "2",
           "Identity."),
        _c(T, "easy", "sin 90° = ?", "1", "0", "½", "√3/2",
           "Standard angles."),
        _c(T, "medium", "sin 2θ = ?", "2 sinθ cosθ", "sin²θ", "2 cos²θ−1 that's cos 2θ form", "1",
           "Double angle."),
        _c(T, "medium", "P(sure event)=?", "1", "0", "½", "∞",
           "Probability."),
        _c(T, "hard", "Variance is?", "E(X²)−[E(X)]²", "E(X)", "Mode", "Only range",
           "Stats."),
        _c(T, "easy", "tan θ = ?", "sinθ/cosθ", "cos/sin", "1/sin", "cos",
           "Definition."),
        _c(T, "hard", "Bayes in JEE is?", "P(Ai|B)=P(B|Ai)P(Ai)/∑P(B|Aj)P(Aj)", "Always 1/2", "Only combinatorics C(n,k)", "Mean of AP",
           "Total probability."),
        _c(T, "medium", "Mean of first n naturals?", "(n+1)/2", "n/2", "n", "n²",
           "Stats/sequences."),
    ]
    return q


def biology_cards() -> list[dict]:
    q: list[dict] = []
    T = "Diversity Cell Genetics"
    q += [
        _c(T, "easy", "Basic unit of life?", "Cell", "Atom as biological unit", "Tissue only", "Organ only",
           "Cell theory."),
        _c(T, "easy", "DNA is?", "Genetic material in cells (double helix)", "Only a protein", "Only a carbohydrate", "A lipid bilayer only",
           "Heredity."),
        _c(T, "medium", "Mitochondria are?", "Powerhouse (ATP)", "Only protein factories (ribosomes)", "Only photosynthetic", "Only vacuoles",
           "Respiration."),
        _c(T, "medium", "Mendel's law of segregation is about?", "Alleles separate at gamete formation", "Independent assortment that's 2nd law", "Linkage always", "Photosynthesis",
           "Genetics."),
        _c(T, "hard", "Codons are?", "Triplets of mRNA bases", "Amino acids themselves", "tRNA only anticodon as codon", "Introns only",
           "Central dogma."),
        _c(T, "easy", "Binomial nomenclature by?", "Linnaeus", "Darwin as naming system", "Mendel", "Watson",
           "Taxonomy."),
        _c(T, "hard", "Operon concept is famous in?", "Prokaryotic gene regulation (lac)", "Human heart", "Nephron", "Stomata only",
           "Molecular biology."),
        _c(T, "medium", "Ribosomes synthesise?", "Proteins", "DNA only", "Lipids only as SER", "ATP only",
           "Translation."),
    ]
    T = "Human Physiology"
    q += [
        _c(T, "easy", "Heart pumps?", "Blood", "Air only", "Lymph only as heart", "Bile only",
           "Circulatory."),
        _c(T, "easy", "Nephron is unit of?", "Kidney", "Liver", "Lung", "Brain",
           "Excretion."),
        _c(T, "medium", "Insulin is secreted by?", "Pancreas (β cells)", "Thyroid", "Adrenal cortex cortisol", "Pituitary ADH",
           "Endocrine."),
        _c(T, "medium", "Alveoli are for?", "Gas exchange", "Filtration of urea", "Bile storage", "Impulse only",
           "Lungs."),
        _c(T, "hard", "SA node is?", "Pacemaker of heart", "Kidney filter", "Liver enzyme", "Retina cell",
           "Cardiac."),
        _c(T, "easy", "RBCs carry?", "Oxygen (haemoglobin)", "Only urea", "Only hormones as primary", "Only bile",
           "Blood."),
        _c(T, "hard", "ADH mainly acts on?", "Kidney collecting ducts (water reabsorption)", "Only pancreas insulin", "Only skin melanin", "Only bones Ca independently of PTH",
           "Osmoregulation."),
        _c(T, "medium", "Synapse is?", "Junction between neurons", "A bone", "A lung sac", "A nephron part named synapse",
           "Neural."),
    ]
    T = "Plant Physiology Ecology Reproduction"
    q += [
        _c(T, "easy", "Photosynthesis occurs in?", "Chloroplasts", "Mitochondria as primary site", "Nucleus", "Ribosomes",
           "Plants."),
        _c(T, "easy", "Stomata mainly exchange?", "Gases (and transpiration)", "Only soil minerals as stomata", "Only DNA", "Only proteins",
           "Leaf."),
        _c(T, "medium", "Light reaction produces?", "ATP and NADPH (and O2 from water)", "Glucose in stroma as light reaction itself", "Only CO2", "Urea",
           "Photochemical."),
        _c(T, "medium", "Double fertilization is in?", "Angiosperms", "All algae equally", "All gymnosperms identically to angio", "Bacteria",
           "Reproduction."),
        _c(T, "hard", "10% law in ecology refers to?", "Energy transfer across trophic levels", "Mendel ratios", "Hardy–Weinberg p+q=1 only", "Cardiac output",
           "Lindeman."),
        _c(T, "easy", "Producers in a food chain are typically?", "Green plants / autotrophs", "Tigers", "Fungi as primary producers typically", "Humans",
           "Ecology."),
        _c(T, "hard", "C4 plants minimise?", "Photorespiration in tropical high light", "All photosynthesis", "Nitrogen fixation always", "Transpiration to zero",
           "Hatch–Slack."),
        _c(T, "medium", "Biodiversity hotspots have?", "High endemism + threat", "Zero species", "Only deserts", "Only polar ice",
           "Conservation."),
    ]
    return q


def stem_notes() -> dict[str, dict]:
    def n(summary, why, sections, **kw):
        return dict(summary=summary, why=why, sections=sections, **kw)

    return notes_from_specs({
        "Mechanics": n(
            "Kinematics, Newton, work-energy, rotation, gravitation.",
            "JEE/NEET mechanics is formula + vector sense. Always write data with units before substituting.",
            [
                ("Laws", ["Inertia; F=ma; action-reaction pairs on different bodies."]),
                ("Energy", ["W=F·s; KE=½mv²; PE=mgh / ½kx²; escape √(2GM/R)."]),
            ],
            formulas=[["p", "mv"], ["v_esc", "√(2GM/R)"], ["ring I", "MR²"]],
            minutes=20, checklist=["Free-body diagram", "Work-energy", "I table"],
        ),
        "Waves Optics Heat": n(
            "SHM/waves, ray+wave optics, thermo first law, Carnot.",
            "YDSE β=λD/d is a JEE staple. Thermo sign convention must match your coaching notes.",
            [
                ("Waves", ["v=fλ; superposition; sound in medium."]),
                ("Optics/Heat", ["Snell; lens formula; ΔU=Q−W; Carnot 1−T2/T1."]),
            ],
            minutes=18, checklist=["v=fλ", "YDSE", "Carnot Kelvin"],
        ),
        "Electricity Magnetism Modern": n(
            "Electrostatics, current, magnetism, EM waves intro, dual nature, atoms/nuclei as in syllabus.",
            "NEET loves photoelectric and Bohr. JEE adds circuits and capacitors numericals.",
            [
                ("E&M", ["Coulomb, Gauss idea, V=IR, C=ε0A/d, B of wire I/r."]),
                ("Modern", ["E=hν, λ=h/p, Kmax=hν−φ."]),
            ],
            minutes=18, checklist=["Ohm", "Photoelectric", "de Broglie"],
        ),
        "Physical Chemistry": n(
            "Mole, states of matter, thermo, equilibrium, kinetics, electro (as per paper).",
            "NEET physical is NCERT numerical. Watch molarity vs molality.",
            [
                ("Core", ["PV=nRT; pH; first-order t½=0.693/k; ΔG=ΔH−TΔS."]),
            ],
            minutes=18, checklist=["Mole", "pH", "Order/half-life"],
        ),
        "Inorganic Chemistry": n(
            "Periodic table, bonding, p-block highlights, d-block, coordination as in NCERT.",
            "NCERT lines are the paper. Electronegativity, oxidation states, exceptions.",
            [
                ("Table", ["Z, groups, F most EN, noble gases, d-block."]),
                ("Bonding", ["Ionic vs covalent, VSEPR idea, oxidation number of O."]),
            ],
            minutes=16, checklist=["F EN", "Oxidation states", "NCERT exceptions"],
        ),
        "Organic Chemistry": n(
            "GOC, hydrocarbons, mechanisms SN1/SN2, named reactions as per syllabus.",
            "Write mechanism arrows in practice even though the paper is MCQ — it cuts errors.",
            [
                ("GOC", ["Inductive, resonance, hyperconjugation, acidity order."]),
                ("Reactions", ["Markovnikov / peroxide; aromatic 4n+2; functional groups."]),
            ],
            minutes=18, checklist=["CnH2n+2", "Electrophile", "SN1 vs SN2"],
        ),
        "Algebra & Coordinate Geometry": n(
            "Quadratic, sequences, complex, straight line, conic intro as per JEE Main map.",
            "JEE Main algebra is speed + identity. Distance formula and slope must be automatic.",
            [
                ("Algebra", ["Vieta, AP/GP, logs, binomial, complex i²=−1."]),
                ("Coord", ["Distance, section, slope, line equations."]),
            ],
            minutes=16, checklist=["3-4-5", "GP infinite sum", "Binomial C(n,0)"],
        ),
        "Calculus & Vectors": n(
            "Limits, continuity, derivatives, integrals, 3D vectors.",
            "sin x / x → 1 and standard derivatives are free marks if drilled.",
            [
                ("Calc", ["Power/trig/exp derivatives; definite integral properties."]),
                ("Vectors", ["Dot |a||b|cosθ; cross magnitude |a||b|sinθ."]),
            ],
            minutes=16, checklist=["sinx/x", "e^x", "dot vs cross"],
        ),
        "Trigonometry Probability Statistics": n(
            "Identities, standard angles, probability axioms, mean/variance.",
            "Don't confuse sin2θ with cos2θ forms under time pressure.",
            [
                ("Trig", ["sin²+cos²=1; double angles; tan=sin/cos."]),
                ("Stats", ["Mean of AP; variance formula; Bayes."]),
            ],
            minutes=14, checklist=["Pythagorean identity", "sin2θ", "P=1 sure"],
        ),
        "Diversity Cell Genetics": n(
            "Living world, cell, biomolecules, genetics, molecular basis.",
            "NEET is NCERT-line. Diagrams of nucleus, DNA, Mendel ratios.",
            [
                ("Cell", ["Organelles; mitochondria ATP; ribosome protein."]),
                ("Genetics", ["Mendel; DNA; codon triplet; lac operon."]),
            ],
            minutes=18, checklist=["Cell theory", "Mendel segregation", "Codon"],
        ),
        "Human Physiology": n(
            "Digestion, breathing, circulation, excretion, neural, chemical coordination.",
            "Highest weightage NEET block. SA node, nephron, insulin, haemoglobin.",
            [
                ("Systems", ["Heart path of blood; alveoli; nephron; synapse; hormones."]),
            ],
            minutes=18, checklist=["SA node", "Nephron", "Insulin pancreas"],
        ),
        "Plant Physiology Ecology Reproduction": n(
            "Photosynthesis, respiration, reproduction in flowering plants, ecology.",
            "C3 vs C4 and 10% law are evergreen. Double fertilization is a one-line must.",
            [
                ("Plant", ["Light vs dark reaction; stomata; angiosperm double fertilization."]),
                ("Ecology", ["Trophic energy 10%; hotspots; producers."]),
            ],
            minutes=16, checklist=["Chloroplast", "Double fertilization", "10% law"],
        ),
    })


JEE_TOPICS = {
    "Physics": ["Mechanics", "Waves Optics Heat", "Electricity Magnetism Modern"],
    "Chemistry": ["Physical Chemistry", "Inorganic Chemistry", "Organic Chemistry"],
    "Mathematics": ["Algebra & Coordinate Geometry", "Calculus & Vectors", "Trigonometry Probability Statistics"],
}

NEET_TOPICS = {
    "Physics": ["Mechanics", "Waves Optics Heat", "Electricity Magnetism Modern"],
    "Chemistry": ["Physical Chemistry", "Inorganic Chemistry", "Organic Chemistry"],
    "Biology": ["Diversity Cell Genetics", "Human Physiology", "Plant Physiology Ecology Reproduction"],
}
