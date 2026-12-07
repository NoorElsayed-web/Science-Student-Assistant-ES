import collections
import collections.abc

# Compatibility shim for experta / frozendict on newer Python versions (e.g., 3.10+)
for _attr in ("Mapping", "MutableMapping", "Sequence", "Iterable"):
    if not hasattr(collections, _attr):
        setattr(collections, _attr, getattr(collections.abc, _attr))

try:
    from experta import Fact, KnowledgeEngine, Rule, W
    HAS_EXPERTA = True
except ImportError:
    HAS_EXPERTA = False


# ====================================================================
#  LESSONS & DIAGNOSTIC QUESTIONS
# ====================================================================
LESSONS = {
    "1": ("newton", "Physics 1: Newton's Second Law"),
    "2": ("ohm", "Physics 2: Ohm's Law"),
    "3": ("chem_eq", "Chemistry 1: Chemical Equations"),
    "4": ("mole", "Chemistry 2: Mole Concept"),
}

LESSON_META = {
    "newton": {
        "subject": "Physics",
        "title": "Newton's Second Law",
        "short": "Force, mass, and acceleration (F = m x a)",
        "formula": "F = m x a",
        "accent": "#2563EB",
    },
    "ohm": {
        "subject": "Physics",
        "title": "Ohm's Law",
        "short": "Voltage, current, and resistance (V = I x R)",
        "formula": "V = I x R",
        "accent": "#0F3D75",
    },
    "chem_eq": {
        "subject": "Chemistry",
        "title": "Chemical Equations",
        "short": "Symbols, reactants, products, and balancing",
        "formula": "Reactants -> Products",
        "accent": "#14B8A6",
    },
    "mole": {
        "subject": "Chemistry",
        "title": "Mole Concept",
        "short": "Avogadro's number, molar mass, and n = m / M",
        "formula": "n = m / M",
        "accent": "#0284C7",
    },
}

QUESTIONS = {
    "newton": [
        "Do you understand the relationship between force, mass, and acceleration?",
        "Can you identify the given values in a problem?",
        "Can you apply the formula F = m x a?",
    ],
    "ohm": [
        "Do you understand the relationship between voltage, current, and resistance?",
        "Can you identify the given values in a problem?",
        "Can you apply the formula V = I x R?",
    ],
    "chem_eq": [
        "Do you know the chemical symbols of common elements (H, O, Na, Cl ...)?",
        "Can you tell the reactants from the products in an equation?",
        "Can you balance a chemical equation?",
    ],
    "mole": [
        "Do you know what a mole means?",
        "Can you calculate the molar mass of a substance?",
        "Can you do mole calculations (n = m / M)?",
    ],
}

KB = {
    # ------------------------------------------------------------ NEWTON
    ("newton", "q1"): {
        "title": "Gap: relationship between force, mass and acceleration",
        "explanation": "Force (N) is a push or pull. Mass (kg) is how much matter an object has. "
                       "Acceleration (m/s2) is how fast the velocity changes.\n"
                       "More force -> more acceleration. More mass -> less acceleration.\n"
                       "F = m x a",
        "example": "Pushing an empty cart and a full cart with the same force:\n"
                   "the empty cart (small mass) speeds up more than the full cart (big mass).",
        "practice": "If you DOUBLE the force on the same mass, the acceleration:\n"
                    "(a) doubles   (b) halves   (c) stays the same",
        "answer": ["a", "doubles"],
    },
    ("newton", "q2"): {
        "title": "Gap: identifying the given values",
        "explanation": "Read the problem and write: what is GIVEN (known values with units) "
                       "and what is UNKNOWN (what you must find).",
        "example": "'A 5 kg box is pushed with a force of 20 N. Find its acceleration.'\n"
                   "Given  : m = 5 kg, F = 20 N\n"
                   "Unknown: a (acceleration)",
        "practice": "'A 2 kg ball is pushed by a force of 10 N. Find its acceleration.'\n"
                    "What is the UNKNOWN?",
        "answer": ["a", "acceleration"],
    },
    ("newton", "q3"): {
        "title": "Gap: applying F = m x a",
        "explanation": "F = m x a\nMultiply the mass (kg) by the acceleration (m/s2) to get the force in newtons (N).",
        "example": "Mass = 5 kg, Acceleration = 2 m/s2\nF = 5 x 2 = 10 N",
        "practice": "Mass = 4 kg, Acceleration = 3 m/s2. Calculate the Force (in N).",
        "answer": ["12"],
    },
    ("newton", "ready"): {
        "title": "You're ready! Challenge time",
        "explanation": "You know the concept, the givens, and the formula. Remember you can rearrange: a = F / m",
        "example": "F = 30 N, m = 6 kg  ->  a = 30 / 6 = 5 m/s2",
        "practice": "A force of 20 N acts on a 4 kg object. Find its acceleration (in m/s2).",
        "answer": ["5"],
    },
    # --------------------------------------------------------------- OHM
    ("ohm", "q1"): {
        "title": "Gap: relationship between voltage, current and resistance",
        "explanation": "Voltage V (volt) pushes the current. Current I (ampere) is the flow of charge. "
                       "Resistance R (ohm) opposes the flow.\n"
                       "More voltage -> more current. More resistance -> less current.\n"
                       "V = I x R",
        "example": "A thin wire (high resistance) lets less current pass than a thick wire "
                   "(low resistance) with the same battery.",
        "practice": "If the resistance increases and the voltage stays the same, the current:\n"
                    "(a) increases   (b) decreases   (c) stays the same",
        "answer": ["b", "decreases"],
    },
    ("ohm", "q2"): {
        "title": "Gap: identifying the given values",
        "explanation": "Write what is GIVEN (V, I or R with units) and what is UNKNOWN.",
        "example": "'A 12 V battery is connected to a 4 ohm resistor. Find the current.'\n"
                   "Given  : V = 12 V, R = 4 ohm\n"
                   "Unknown: I (current)",
        "practice": "'A bulb has a current of 3 A and a resistance of 4 ohm. Find the voltage.'\n"
                    "What is the UNKNOWN?",
        "answer": ["v", "voltage"],
    },
    ("ohm", "q3"): {
        "title": "Gap: applying V = I x R",
        "explanation": "V = I x R\nMultiply current (A) by resistance (ohm) to get voltage (V).",
        "example": "I = 2 A, R = 5 ohm\nV = 2 x 5 = 10 V",
        "practice": "I = 3 A, R = 4 ohm. Calculate the Voltage (in V).",
        "answer": ["12"],
    },
    ("ohm", "ready"): {
        "title": "You're ready! Challenge time",
        "explanation": "You can rearrange the law: I = V / R and R = V / I",
        "example": "V = 12 V, R = 3 ohm  ->  I = 12 / 3 = 4 A",
        "practice": "V = 24 V, R = 6 ohm. Find the current (in A).",
        "answer": ["4"],
    },
    # ----------------------------------------------------- CHEMICAL EQUATIONS
    ("chem_eq", "q1"): {
        "title": "Gap: chemical symbols",
        "explanation": "Every element has a symbol of 1 or 2 letters (the first is capital):\n"
                       "H = hydrogen, O = oxygen, Na = sodium, Cl = chlorine, Fe = iron, C = carbon",
        "example": "Sodium chloride (table salt) = Na + Cl -> NaCl",
        "practice": "What is the chemical symbol of sodium?",
        "answer": ["na"],
    },
    ("chem_eq", "q2"): {
        "title": "Gap: reactants and products",
        "explanation": "In an equation, the REACTANTS (what you start with) are on the left, "
                       "the PRODUCTS (what you get) are on the right, separated by an arrow.\n"
                       "Reactants -> Products",
        "example": "H2 + O2 -> H2O\nReactants: H2 and O2\nProduct  : H2O",
        "practice": "In the equation  Mg + O2 -> MgO , what is the product?",
        "answer": ["mgo"],
    },
    ("chem_eq", "q3"): {
        "title": "Gap: balancing equations",
        "explanation": "The number of atoms of each element must be EQUAL on both sides.\n"
                       "Steps: 1) count atoms on each side  2) add coefficients in front of formulas "
                       "(never change the small subscripts)  3) re-count.",
        "example": "H2 + O2 -> H2O has 2 O on the left but 1 O on the right.\n"
                   "Put 2 before H2O : H2 + O2 -> 2H2O  (now 4 H on the right)\n"
                   "Put 2 before H2  : 2H2 + O2 -> 2H2O  (balanced!)",
        "practice": "Balance:  N2 + H2 -> NH3\nWhat is the coefficient in front of H2?",
        "answer": ["3"],
    },
    ("chem_eq", "ready"): {
        "title": "You're ready! Challenge time",
        "explanation": "You know symbols, reactants/products and balancing. Try a harder one.",
        "example": "2H2 + O2 -> 2H2O",
        "practice": "Balance:  CH4 + O2 -> CO2 + H2O\nWhat is the coefficient in front of O2?",
        "answer": ["2"],
    },
    # -------------------------------------------------------------- MOLE
    ("mole", "q1"): {
        "title": "Gap: meaning of a mole",
        "explanation": "A mole is a counting unit, like a dozen = 12.\n"
                       "1 mole = 6.022 x 10^23 particles (atoms, molecules, ions).",
        "example": "2 moles of atoms = 2 x 6.022 x 10^23 = 1.204 x 10^24 atoms",
        "practice": "How many particles are in 1 mole?\n"
                    "(a) 6.022 x 10^23   (b) 12   (c) 100",
        "answer": ["a"],
    },
    ("mole", "q2"): {
        "title": "Gap: molar mass",
        "explanation": "Molar mass (M, g/mol) = the sum of the atomic masses of all atoms in the formula.",
        "example": "H2O (H = 1, O = 16)\nM = 2 x 1 + 16 = 18 g/mol",
        "practice": "Calculate the molar mass of CO2 (C = 12, O = 16) in g/mol.",
        "answer": ["44"],
    },
    ("mole", "q3"): {
        "title": "Gap: mole calculations",
        "explanation": "n = m / M\nn = number of moles, m = mass (g), M = molar mass (g/mol)",
        "example": "36 g of water, M = 18 g/mol\nn = 36 / 18 = 2 mol",
        "practice": "22 g of CO2 (M = 44 g/mol). How many moles is that?",
        "answer": ["0.5"],
    },
    ("mole", "ready"): {
        "title": "You're ready! Challenge time",
        "explanation": "You can also find the mass: m = n x M",
        "example": "n = 3 mol of H2O (M = 18)  ->  m = 3 x 18 = 54 g",
        "practice": "What is the mass of 2 mol of NaCl? (Na = 23, Cl = 35.5)",
        "answer": ["117"],
    },
}

EXERCISES = {
    ("newton", "q1"): {
        "easy": ("Hint: more push = more speed-up.\nIf you push a cart harder, does it accelerate more? (yes/no)", ["yes"]),
        "hard": ("The same force acts on object A (2 kg) and object B (4 kg).\n"
                 "A's acceleration is:  (a) double B's   (b) half of B's   (c) equal", ["a"]),
    },
    ("newton", "q2"): {
        "easy": ("'A 3 kg block is pulled with 9 N. Find its acceleration.'\nIs 9 N the mass or the force? (mass/force)", ["force"]),
        "hard": ("'A force of 50 N makes a body accelerate at 5 m/s2. Find its mass.'\nWhat is the UNKNOWN?", ["mass", "m"]),
    },
    ("newton", "q3"): {
        "easy": ("Hint: just multiply.  m = 2 kg, a = 3 m/s2.  F = ? (N)", ["6"]),
        "hard": ("A 1200 kg car accelerates at 2.5 m/s2. Find the force (in N).", ["3000"]),
    },
    ("newton", "ready"): {
        "easy": ("Hint: a = F / m.  F = 12 N, m = 3 kg.  a = ? (m/s2)", ["4"]),
        "hard": ("A 60 N force acts on a 12 kg object. Then the force DOUBLES.\nWhat is the new acceleration (m/s2)?", ["10"]),
    },
    ("ohm", "q1"): {
        "easy": ("Hint: a thin wire resists the current.\nWith HIGH resistance, is it easier or harder for current to flow? (easier/harder)", ["harder"]),
        "hard": ("Same battery. Resistor A = 2 ohm, resistor B = 4 ohm.\nWhich one gets more current? (A/B)", ["a"]),
    },
    ("ohm", "q2"): {
        "easy": ("'A 12 V battery is connected to a 4 ohm resistor. Find the current.'\nIs 4 ohm the voltage or the resistance? (voltage/resistance)", ["resistance"]),
        "hard": ("'A heater draws 5 A from a 220 V supply. Find its resistance.'\nWhat is the UNKNOWN?", ["resistance", "r"]),
    },
    ("ohm", "q3"): {
        "easy": ("Hint: just multiply.  I = 1 A, R = 7 ohm.  V = ? (V)", ["7"]),
        "hard": ("A 15 ohm resistor carries a current of 0.4 A. Find the voltage (in V).", ["6"]),
    },
    ("ohm", "ready"): {
        "easy": ("Hint: I = V / R.  V = 10 V, R = 5 ohm.  I = ? (A)", ["2"]),
        "hard": ("A 9 V battery drives a current of 0.3 A. Find the resistance (in ohm).", ["30"]),
    },
    ("chem_eq", "q1"): {
        "easy": ("Hint: the first letter is capital.\nWhat is the chemical symbol of oxygen?", ["o"]),
        "hard": ("What is the chemical symbol of iron?", ["fe"]),
    },
    ("chem_eq", "q2"): {
        "easy": ("In  H2 + Cl2 -> 2HCl , is HCl a reactant or a product? (reactant/product)", ["product"]),
        "hard": ("In  2Na + Cl2 -> 2NaCl , how many reactants are there?", ["2"]),
    },
    ("chem_eq", "q3"): {
        "easy": ("Hint: count the atoms.\nIn  2H2 + O2 -> 2H2O , how many H atoms are on the left side?", ["4"]),
        "hard": ("Balance:  Al + O2 -> Al2O3\nWhat is the coefficient in front of Al?", ["4"]),
    },
    ("chem_eq", "ready"): {
        "easy": ("Balance:  Mg + O2 -> MgO\nWhat is the coefficient in front of MgO?", ["2"]),
        "hard": ("Balance:  C3H8 + O2 -> CO2 + H2O\nWhat is the coefficient in front of O2?", ["5"]),
    },
    ("mole", "q1"): {
        "easy": ("True or false: 1 mole of ANY substance contains the same number of particles. (true/false)", ["true"]),
        "hard": ("How many atoms are in 2 moles of carbon?\n"
                 "(a) 1.204 x 10^24   (b) 6.022 x 10^23   (c) 12", ["a"]),
    },
    ("mole", "q2"): {
        "easy": ("Hint: add the atomic masses.  Molar mass of O2 (O = 16) in g/mol?", ["32"]),
        "hard": ("Calculate the molar mass of H2SO4 (H = 1, S = 32, O = 16) in g/mol.", ["98"]),
    },
    ("mole", "q3"): {
        "easy": ("Hint: n = m / M.  m = 18 g, M = 9 g/mol.  n = ? (mol)", ["2"]),
        "hard": ("How many moles are in 196 g of H2SO4 (M = 98 g/mol)?", ["2"]),
    },
    ("mole", "ready"): {
        "easy": ("Hint: m = n x M.  n = 2 mol, M = 10 g/mol.  m = ? (g)", ["20"]),
        "hard": ("What is the mass of 0.5 mol of CaCO3? (Ca = 40, C = 12, O = 16)", ["50"]),
    },
}

WRONG = {
    ("newton", "q1", "easy"): {"no": "A bigger force gives a bigger acceleration (a = F / m), so pushing harder DOES speed the cart up more.",
                               "*": "Answer with yes or no. A bigger force gives a bigger acceleration."},
    ("newton", "q1", "medium"): {"b": "Halving would happen if you doubled the MASS, not the force. More force -> more acceleration.",
                                 "c": "The acceleration does change: F = m x a, so if F doubles and m stays the same, a doubles."},
    ("newton", "q1", "hard"): {"b": "You flipped it. a = F / m, so the SMALLER mass (A) accelerates MORE.",
                               "c": "The acceleration would be equal only if the masses were equal, but 2 kg and 4 kg are different."},
    ("newton", "q2", "easy"): {"mass": "N (newton) is the unit of FORCE. Mass is measured in kg."},
    ("newton", "q2", "medium"): {"f": "F = 10 N is GIVEN in the problem. The unknown is what the question asks you to find: the acceleration.",
                                 "force": "The force (10 N) is GIVEN. The question asks for the acceleration.",
                                 "mass": "The mass (2 kg) is GIVEN. The question asks for the acceleration."},
    ("newton", "q2", "hard"): {"force": "The force (50 N) is GIVEN. The question asks for the mass.",
                               "f": "The force (50 N) is GIVEN. The question asks for the mass.",
                               "a": "The acceleration (5 m/s2) is GIVEN. The question asks for the mass.",
                               "acceleration": "The acceleration (5 m/s2) is GIVEN. The question asks for the mass."},
    ("newton", "q3", "easy"): {"5": "You ADDED 2 + 3. F = m x a means you MULTIPLY."},
    ("newton", "q3", "medium"): {"7": "You ADDED 4 + 3. F = m x a means you MULTIPLY: 4 x 3.",
                                 "1.33": "You DIVIDED the mass by the acceleration. The formula is F = m x a: multiply.",
                                 "0.75": "You DIVIDED the acceleration by the mass. The formula is F = m x a: multiply."},
    ("newton", "q3", "hard"): {"1202.5": "You ADDED the numbers. Multiply: 1200 x 2.5.",
                               "480": "You DIVIDED 1200 by 2.5. The formula is F = m x a: multiply."},
    ("newton", "ready", "easy"): {"36": "You MULTIPLIED 12 x 3. To find the acceleration you DIVIDE: a = F / m.",
                                  "15": "You ADDED. To find the acceleration you DIVIDE: a = F / m."},
    ("newton", "ready", "medium"): {"80": "You MULTIPLIED 20 x 4. To find the acceleration you DIVIDE: a = F / m.",
                                    "0.2": "You divided the wrong way round (4 / 20). It is F / m = 20 / 4."},
    ("newton", "ready", "hard"): {"5": "You forgot that the force DOUBLES. New F = 120 N, then a = 120 / 12.",
                                  "1440": "You MULTIPLIED 120 x 12. For the acceleration you DIVIDE: a = F / m."},
    ("ohm", "q1", "easy"): {"easier": "Resistance OPPOSES the current, so MORE resistance makes it HARDER for current to flow."},
    ("ohm", "q1", "medium"): {"a": "I = V / R: when R gets bigger, I gets SMALLER.",
                              "c": "The current does change: I = V / R, so a different R gives a different I."},
    ("ohm", "q1", "hard"): {"b": "B has the BIGGER resistance, so it gets LESS current (I = V / R). A gets more."},
    ("ohm", "q2", "easy"): {"voltage": "ohm is the unit of RESISTANCE. Voltage is measured in volts (V)."},
    ("ohm", "q2", "medium"): {"i": "The current (3 A) is GIVEN. The question asks for the voltage.",
                              "current": "The current (3 A) is GIVEN. The question asks for the voltage.",
                              "r": "The resistance (4 ohm) is GIVEN. The question asks for the voltage.",
                              "resistance": "The resistance (4 ohm) is GIVEN. The question asks for the voltage."},
    ("ohm", "q2", "hard"): {"voltage": "The voltage (220 V) is GIVEN. The question asks for the resistance.",
                            "v": "The voltage (220 V) is GIVEN. The question asks for the resistance.",
                            "current": "The current (5 A) is GIVEN. The question asks for the resistance.",
                            "i": "The current (5 A) is GIVEN. The question asks for the resistance."},
    ("ohm", "q3", "easy"): {"8": "You ADDED 1 + 7. V = I x R means you MULTIPLY."},
    ("ohm", "q3", "medium"): {"7": "You ADDED 3 + 4. V = I x R means you MULTIPLY.",
                              "0.75": "You DIVIDED the current by the resistance. V = I x R: multiply."},
    ("ohm", "q3", "hard"): {"15.4": "You ADDED the numbers. V = I x R means you MULTIPLY: 15 x 0.4.",
                            "37.5": "You DIVIDED 15 by 0.4. V = I x R: multiply."},
    ("ohm", "ready", "easy"): {"50": "You MULTIPLIED 10 x 5. To find the current you DIVIDE: I = V / R."},
    ("ohm", "ready", "medium"): {"144": "You MULTIPLIED 24 x 6. To find the current you DIVIDE: I = V / R.",
                                 "0.25": "You divided the wrong way round (6 / 24). It is V / R = 24 / 6."},
    ("ohm", "ready", "hard"): {"2.7": "You MULTIPLIED 9 x 0.3. To find the resistance you DIVIDE: R = V / I."},
    ("chem_eq", "q1", "easy"): {"*": "The symbol of oxygen is just the capital letter O."},
    ("chem_eq", "q1", "medium"): {"s": "S is sulfur. Sodium's symbol is Na (from the Latin 'natrium').",
                                  "so": "That is not an element symbol. Sodium is Na."},
    ("chem_eq", "q1", "hard"): {"i": "I is iodine. Iron is Fe (from the Latin 'ferrum').",
                                "ir": "Ir is iridium. Iron is Fe (from the Latin 'ferrum')."},
    ("chem_eq", "q2", "easy"): {"reactant": "HCl is on the RIGHT of the arrow, and the right side holds the PRODUCTS."},
    ("chem_eq", "q2", "medium"): {"mg": "Mg is on the LEFT of the arrow, so it is a reactant.",
                                  "o2": "O2 is on the LEFT of the arrow, so it is a reactant. The product is on the right: MgO."},
    ("chem_eq", "q2", "hard"): {"1": "Count EVERYTHING on the left of the arrow: Na and Cl2 are 2 different reactants.",
                                "3": "You also counted NaCl, which is a product. Only the LEFT side counts.",
                                "4": "You counted the coefficients. Count the different substances on the left: Na and Cl2."},
    ("chem_eq", "q3", "easy"): {"2": "The coefficient 2 multiplies the subscript 2: 2 x 2 = 4 H atoms."},
    ("chem_eq", "q3", "medium"): {"2": "2NH3 has 6 H atoms on the right, so H2 needs coefficient 3 (3 x 2 = 6 H).",
                                  "1": "1 H2 gives only 2 H atoms, but 2NH3 has 6 H. You need 3 H2."},
    ("chem_eq", "q3", "hard"): {"2": "2 Al would give only 2 Al atoms, but 2Al2O3 needs 4 Al atoms.",
                                "3": "3 is the coefficient of O2 in the balanced equation, not Al. Al needs 4.",
                                "1": "1 Al is not enough: 2Al2O3 contains 4 Al atoms, so you need 4 Al."},
    ("chem_eq", "ready", "easy"): {"1": "MgO has only 1 O, but O2 has 2 O, so you need 2 MgO."},
    ("chem_eq", "ready", "medium"): {"1": "Count O on the right: CO2 has 2 and 2H2O has 2, total 4 O. Each O2 gives 2 O, so you need 2 O2.",
                                     "4": "4 is the number of O ATOMS on the right, not the number of O2 molecules."},
    ("chem_eq", "ready", "hard"): {"3": "3 is the coefficient of CO2. Count O on the right: 3 x 2 + 4 x 1 = 10 atoms, so O2 needs 5.",
                                   "10": "10 is the number of O ATOMS. Each O2 has 2 atoms, so you need 5 O2."},
    ("mole", "q1", "easy"): {"false": "A mole is a fixed counting number (6.022 x 10^23) for ANY substance, like a dozen is always 12."},
    ("mole", "q1", "medium"): {"b": "12 is a DOZEN, not a mole.", "c": "100 is not the mole number. A mole is 6.022 x 10^23."},
    ("mole", "q1", "hard"): {"b": "6.022 x 10^23 is for ONE mole. You have 2 moles, so double it.",
                             "c": "12 is a dozen. 2 moles = 2 x 6.022 x 10^23 atoms."},
    ("mole", "q2", "easy"): {"16": "You counted only one O. O2 has TWO O atoms: 2 x 16 = 32."},
    ("mole", "q2", "medium"): {"28": "You counted only one O. CO2 has TWO O atoms: 12 + 2 x 16 = 44."},
    ("mole", "q2", "hard"): {"34": "You forgot the oxygen. H2SO4 = 2 x 1 + 32 + 4 x 16 = 98.",
                             "*": "Multiply each atomic mass by its subscript (H x2, S x1, O x4), then add."},
    ("mole", "q3", "easy"): {"162": "You MULTIPLIED. n = m / M means you DIVIDE.",
                             "0.5": "You divided the wrong way round (M / m). It is m / M = 18 / 9."},
    ("mole", "q3", "medium"): {"2": "You divided the wrong way round (44 / 22). It is m / M = 22 / 44.",
                               "968": "You MULTIPLIED. n = m / M means you DIVIDE."},
    ("mole", "q3", "hard"): {"0.5": "You divided the wrong way round (98 / 196). It is m / M = 196 / 98.",
                             "19208": "You MULTIPLIED. n = m / M means you DIVIDE."},
    ("mole", "ready", "easy"): {"0.2": "You DIVIDED. To find the mass you MULTIPLY: m = n x M.",
                                "5": "You divided M by n. The formula is m = n x M: multiply."},
    ("mole", "ready", "medium"): {"58.5": "58.5 g is the mass of only 1 mol. You have 2 mol, so multiply by 2."},
    ("mole", "ready", "hard"): {"100": "100 g/mol is the MOLAR MASS of CaCO3. The mass = n x M = 0.5 x 100.",
                                "200": "You divided M by n (100 / 0.5). The formula is m = n x M: multiply."},
}

SIMPLE = {
    ("newton", "q1"): "Think of pushing a shopping cart:\n"
                      "- Push HARDER -> it speeds up MORE.\n"
                      "- Same push on a HEAVIER cart -> it speeds up LESS.\n"
                      "In one line: F = m x a   and   a = F / m",
    ("newton", "q2"): "Two steps:\n"
                      "1) Underline the numbers WITH units -> these are GIVEN.\n"
                      "2) Find the word 'find' or 'calculate' -> that is the UNKNOWN.\n"
                      "Units help: kg = mass, N = force, m/s2 = acceleration.",
    ("newton", "q3"): "Four steps: 1) write F = m x a   2) put in the numbers   3) MULTIPLY   4) the unit is N.\n"
                      "Example: m = 2 kg, a = 5 m/s2  ->  F = 2 x 5 = 10 N",
    ("newton", "ready"): "Same 3 steps: write the formula, put in the numbers, calculate.\n"
                         "To find the acceleration, DIVIDE: a = F / m",
    ("ohm", "q1"): "Think of water in a pipe:\n"
                   "- Voltage = the water PRESSURE.   - Current = the FLOW.   - Resistance = how NARROW the pipe is.\n"
                   "More pressure -> more flow. Narrower pipe -> less flow.   V = I x R",
    ("ohm", "q2"): "The units tell you which is which: V = voltage, A = current, ohm = resistance.\n"
                   "Underline what is given. The thing after 'find' is the UNKNOWN.",
    ("ohm", "q3"): "Four steps: 1) write V = I x R   2) put in the numbers   3) MULTIPLY   4) the unit is volt (V).\n"
                   "Example: I = 2 A, R = 3 ohm  ->  V = 2 x 3 = 6 V",
    ("ohm", "ready"): "To find the current, DIVIDE: I = V / R.\n"
                      "Example: V = 6 V, R = 3 ohm  ->  I = 6 / 3 = 2 A",
    ("chem_eq", "q1"): "A symbol has 1 or 2 letters. The first is CAPITAL, the second is small.\n"
                       "H hydrogen, O oxygen, C carbon, N nitrogen, Na sodium, Cl chlorine, Fe iron",
    ("chem_eq", "q2"): "Read the equation like a recipe:\n"
                       "LEFT = ingredients (reactants),  ARROW = 'makes',  RIGHT = result (products).",
    ("chem_eq", "q3"): "Balancing = the same number of each atom on BOTH sides.\n"
                       "1) count atoms on each side  2) change the big numbers in front (coefficients), "
                       "NEVER the small subscripts  3) count again.",
    ("chem_eq", "ready"): "Go in order: symbols -> reactants/products -> balance.\n"
                          "Balance O and H LAST, because they usually appear in many places.",
    ("mole", "q1"): "A mole is just a NUMBER, like a dozen = 12.\n"
                    "1 mole = 6.022 x 10^23 pieces. 1 mole of anything has that many pieces.",
    ("mole", "q2"): "Three steps: 1) write each atom and how many there are  2) count x atomic mass  3) add.\n"
                    "Example CO2: C = 1 x 12,  O = 2 x 16  ->  12 + 32 = 44 g/mol",
    ("mole", "q3"): "Remember: n = m / M  (moles = mass / molar mass).\n"
                    "Example: m = 10 g, M = 5 g/mol  ->  n = 10 / 5 = 2 mol",
    ("mole", "ready"): "To find the mass, MULTIPLY: m = n x M.\n"
                       "Example: n = 2 mol, M = 5 g/mol  ->  m = 2 x 5 = 10 g",
}

RETRY = {
    ("newton", "q1"): ("The same force pushes a 1 kg ball and a 10 kg ball. Which one accelerates more? (1 kg/10 kg)",
                       ["1 kg", "1kg", "1"], "a = F / m: the smaller mass gives the larger acceleration -> the 1 kg ball."),
    ("newton", "q2"): ("'A 6 kg cart accelerates at 2 m/s2. Find the force.'  What is the UNKNOWN?",
                       ["force", "f"], "Given: m = 6 kg, a = 2 m/s2.  Unknown: F (force)."),
    ("newton", "q3"): ("m = 5 kg, a = 4 m/s2.  Find F (in N).",
                       ["20"], "F = m x a = 5 x 4 = 20 N"),
    ("newton", "ready"): ("F = 18 N, m = 6 kg.  Find a (in m/s2).",
                          ["3"], "a = F / m = 18 / 6 = 3 m/s2"),
    ("ohm", "q1"): ("Same battery, but a WIDER wire (less resistance). Does the current increase or decrease? (increase/decrease)",
                    ["increase", "increases"], "I = V / R: smaller R gives a larger I -> the current increases."),
    ("ohm", "q2"): ("'A 10 V supply is connected to a 5 ohm resistor. Find the current.'  What is the UNKNOWN?",
                    ["current", "i"], "Given: V = 10 V, R = 5 ohm.  Unknown: I (current)."),
    ("ohm", "q3"): ("I = 4 A, R = 2 ohm.  Find V (in V).",
                    ["8"], "V = I x R = 4 x 2 = 8 V"),
    ("ohm", "ready"): ("V = 18 V, R = 6 ohm.  Find I (in A).",
                       ["3"], "I = V / R = 18 / 6 = 3 A"),
    ("chem_eq", "q1"): ("What is the chemical symbol of chlorine?",
                        ["cl"], "The symbol of chlorine is Cl (capital C, small l)."),
    ("chem_eq", "q2"): ("In  C + O2 -> CO2 , what is the product?",
                        ["co2"], "The product is on the RIGHT of the arrow: CO2."),
    ("chem_eq", "q3"): ("Balance:  H2 + Cl2 -> HCl\nWhat is the coefficient in front of HCl?",
                        ["2"], "Cl2 has 2 Cl atoms, so we need 2 HCl. Then 2 HCl has 2 H, which matches H2:  H2 + Cl2 -> 2HCl"),
    ("chem_eq", "ready"): ("Balance:  Na + Cl2 -> NaCl\nWhat is the coefficient in front of Na?",
                           ["2"], "Cl2 has 2 Cl, so we need 2 NaCl. Then 2 Na on the left:  2Na + Cl2 -> 2NaCl"),
    ("mole", "q1"): ("How many particles are in 3 moles?\n(a) 3 x 6.022 x 10^23   (b) 6.022 x 10^23   (c) 3",
                     ["a"], "1 mole = 6.022 x 10^23 particles, so 3 moles = 3 x 6.022 x 10^23."),
    ("mole", "q2"): ("Calculate the molar mass of CH4 (C = 12, H = 1) in g/mol.",
                     ["16"], "C = 1 x 12 = 12,  H = 4 x 1 = 4  ->  12 + 4 = 16 g/mol"),
    ("mole", "q3"): ("m = 100 g, M = 20 g/mol.  Find n (in mol).",
                     ["5"], "n = m / M = 100 / 20 = 5 mol"),
    ("mole", "ready"): ("What is the mass of 3 mol of CO2? (M = 44 g/mol)",
                        ["132"], "m = n x M = 3 x 44 = 132 g"),
}

STUDY_TIPS = [
    {
        "title": "Write Givens & Unknowns First",
        "desc": "List every known quantity with its unit before picking a formula.",
        "icon": "list",
    },
    {
        "title": "Check Units Every Time",
        "desc": "Force in N, mass in kg, voltage in V, current in A, molar mass in g/mol.",
        "icon": "ruler",
    },
    {
        "title": "Never Alter Subscripts",
        "desc": "When balancing equations, change only the coefficients in front of formulas.",
        "icon": "flask",
    },
    {
        "title": "Rearrange Formulas Safely",
        "desc": "Practice isolating variables: a = F / m, I = V / R, and m = n x M.",
        "icon": "calc",
    },
    {
        "title": "Visualize the Concept",
        "desc": "Think of shopping carts for Newton's Law and water pipes for Ohm's Law.",
        "icon": "bulb",
    },
    {
        "title": "Practice Step by Step",
        "desc": "Learn from mistakes using targeted hints, then verify with a new problem.",
        "icon": "check",
    },
]


# ====================================================================
#  HELPERS
# ====================================================================
def check_answer(user_answer, accepted):
    """Compare user answer against accepted text or numeric answers."""
    user_answer = user_answer.strip().lower()
    if not user_answer:
        return False
    if user_answer in accepted:
        return True
    try:
        val = float(user_answer)
        return any(abs(val - float(a)) < 1e-6 for a in accepted)
    except ValueError:
        return False


def get_exercise(lesson, gap, level):
    """Return (question, accepted_answers) for a given lesson, gap, and level."""
    if level == "medium":
        item = KB[(lesson, gap)]
        return item["practice"], item["answer"]
    return EXERCISES[(lesson, gap)][level]


def find_reason(lesson, gap, level, user_answer):
    """Return the targeted misconception explanation for a wrong answer."""
    reasons = WRONG.get((lesson, gap, level), {})
    for wrong_answer, reason in reasons.items():
        if wrong_answer != "*" and check_answer(user_answer, [wrong_answer]):
            return reason
    return reasons.get("*", "Check your steps again and compare them with the solved example.")


# ====================================================================
#  EXPERTA INFERENCE ENGINE (WITH CLOUD-SAFE RULE FALLBACK)
# ====================================================================
OUTCOME_FEEDBACK = {
    "mastered": (
        "Mastered",
        "Excellent! You solved the HARD question too. You've mastered this skill.",
    ),
    "good": (
        "Good Progress",
        "Good job! You got the medium one but missed the hard one. Review the solved example and try again.",
    ),
    "practice": (
        "Keep Practicing",
        "You needed the easier question. Re-read the explanation and the example, then practice more.",
    ),
    "review": (
        "Needs Review",
        "This skill needs more work. Read the explanation again from the start, or ask your teacher, then try again.",
    ),
}


def _fallback_diagnose_gap(lesson: str, q1: str, q2: str, q3: str) -> tuple[str, str]:
    """Pure-Python equivalent of the diagnostic rules when experta is unavailable."""
    if q1 == "no":
        return (lesson, "q1")
    if q2 == "no":
        return (lesson, "q2")
    if q3 == "no":
        return (lesson, "q3")
    return (lesson, "ready")


if HAS_EXPERTA:

    class StudentDiagnosisEngine(KnowledgeEngine):
        """Non-blocking experta KnowledgeEngine for diagnosing learning gaps and feedback."""

        def __init__(self):
            super().__init__()
            self.diagnosed_gap = None
            self.feedback_message = None

        # Newton's Second Law
        @Rule(Fact(action="diagnose"), Fact(lesson="newton"), Fact(q1="no"), Fact(q2=W()), Fact(q3=W()))
        def newton_0(self):
            self.diagnosed_gap = ("newton", "q1")

        @Rule(Fact(action="diagnose"), Fact(lesson="newton"), Fact(q1="yes"), Fact(q2="no"), Fact(q3=W()))
        def newton_1(self):
            self.diagnosed_gap = ("newton", "q2")

        @Rule(Fact(action="diagnose"), Fact(lesson="newton"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="no"))
        def newton_2(self):
            self.diagnosed_gap = ("newton", "q3")

        @Rule(Fact(action="diagnose"), Fact(lesson="newton"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="yes"))
        def newton_3(self):
            self.diagnosed_gap = ("newton", "ready")

        # Ohm's Law
        @Rule(Fact(action="diagnose"), Fact(lesson="ohm"), Fact(q1="no"), Fact(q2=W()), Fact(q3=W()))
        def ohm_0(self):
            self.diagnosed_gap = ("ohm", "q1")

        @Rule(Fact(action="diagnose"), Fact(lesson="ohm"), Fact(q1="yes"), Fact(q2="no"), Fact(q3=W()))
        def ohm_1(self):
            self.diagnosed_gap = ("ohm", "q2")

        @Rule(Fact(action="diagnose"), Fact(lesson="ohm"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="no"))
        def ohm_2(self):
            self.diagnosed_gap = ("ohm", "q3")

        @Rule(Fact(action="diagnose"), Fact(lesson="ohm"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="yes"))
        def ohm_3(self):
            self.diagnosed_gap = ("ohm", "ready")

        # Chemical Equations
        @Rule(Fact(action="diagnose"), Fact(lesson="chem_eq"), Fact(q1="no"), Fact(q2=W()), Fact(q3=W()))
        def chem_eq_0(self):
            self.diagnosed_gap = ("chem_eq", "q1")

        @Rule(Fact(action="diagnose"), Fact(lesson="chem_eq"), Fact(q1="yes"), Fact(q2="no"), Fact(q3=W()))
        def chem_eq_1(self):
            self.diagnosed_gap = ("chem_eq", "q2")

        @Rule(Fact(action="diagnose"), Fact(lesson="chem_eq"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="no"))
        def chem_eq_2(self):
            self.diagnosed_gap = ("chem_eq", "q3")

        @Rule(Fact(action="diagnose"), Fact(lesson="chem_eq"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="yes"))
        def chem_eq_3(self):
            self.diagnosed_gap = ("chem_eq", "ready")

        # Mole Concept
        @Rule(Fact(action="diagnose"), Fact(lesson="mole"), Fact(q1="no"), Fact(q2=W()), Fact(q3=W()))
        def mole_0(self):
            self.diagnosed_gap = ("mole", "q1")

        @Rule(Fact(action="diagnose"), Fact(lesson="mole"), Fact(q1="yes"), Fact(q2="no"), Fact(q3=W()))
        def mole_1(self):
            self.diagnosed_gap = ("mole", "q2")

        @Rule(Fact(action="diagnose"), Fact(lesson="mole"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="no"))
        def mole_2(self):
            self.diagnosed_gap = ("mole", "q3")

        @Rule(Fact(action="diagnose"), Fact(lesson="mole"), Fact(q1="yes"), Fact(q2="yes"), Fact(q3="yes"))
        def mole_3(self):
            self.diagnosed_gap = ("mole", "ready")

        # Feedback rules
        @Rule(Fact(action="feedback"), Fact(result="mastered"))
        def result_0(self):
            self.feedback_message = OUTCOME_FEEDBACK["mastered"]

        @Rule(Fact(action="feedback"), Fact(result="good"))
        def result_1(self):
            self.feedback_message = OUTCOME_FEEDBACK["good"]

        @Rule(Fact(action="feedback"), Fact(result="practice"))
        def result_2(self):
            self.feedback_message = OUTCOME_FEEDBACK["practice"]

        @Rule(Fact(action="feedback"), Fact(result="review"))
        def result_3(self):
            self.feedback_message = OUTCOME_FEEDBACK["review"]


def diagnose_gap(lesson: str, q1: str, q2: str, q3: str) -> tuple[str, str]:
    """Run experta inference (or pure-Python fallback) to determine the learning gap."""
    if not HAS_EXPERTA:
        return _fallback_diagnose_gap(lesson, q1, q2, q3)
    engine = StudentDiagnosisEngine()
    engine.reset()
    engine.declare(Fact(action="diagnose"), Fact(lesson=lesson), Fact(q1=q1), Fact(q2=q2), Fact(q3=q3))
    engine.run()
    return engine.diagnosed_gap


def get_outcome_feedback(outcome: str) -> tuple[str, str]:
    """Run experta inference (or pure-Python fallback) to retrieve final feedback."""
    if not HAS_EXPERTA:
        return OUTCOME_FEEDBACK[outcome]
    engine = StudentDiagnosisEngine()
    engine.reset()
    engine.declare(Fact(action="feedback"), Fact(result=outcome))
    engine.run()
    return engine.feedback_message
