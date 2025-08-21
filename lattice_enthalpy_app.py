import streamlit as st
import pandas as pd
import json

# Define the Born-Haber cycle data for multiple compounds
# The data includes the overall reaction, enthalpy of formation, and a list of steps.
# Each step has a name, symbol, chemical equation, value, and explanation.
# The `species` key is added to track the chemical species at each energy level.
BORN_HABER_DATA = {
    "NaCl": {
        "title": "Born-Haber Cycle for Sodium Chloride (NaCl)",
        "overall_reaction": "Na(s) + 1/2Cl₂(g) → NaCl(s)",
        "enthalpy_formation": -411,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Na(s) → Na(g)", "value": 107, "species": "Na(g) + 1/2Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion", "equation": "Na(g) → Na⁺(g) + e⁻", "value": 496, "species": "Na⁺(g) + e⁻ + 1/2Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2Cl₂(g) → Cl(g)", "value": 121.5, "species": "Na⁺(g) + Cl(g) + e⁻"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA", "equation": "Cl(g) + e⁻ → Cl⁻(g)", "value": -349, "species": "Na⁺(g) + Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Na⁺(g) + Cl⁻(g) → NaCl(s)", "value": -787, "species": "NaCl(s)"},
        ]
    },
    "MgO": {
        "title": "Born-Haber Cycle for Magnesium Oxide (MgO)",
        "overall_reaction": "Mg(s) + 1/2O₂(g) → MgO(s)",
        "enthalpy_formation": -602,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Mg(s) → Mg(g)", "value": 148, "species": "Mg(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Mg(g) → Mg⁺(g) + e⁻", "value": 738, "species": "Mg⁺(g) + e⁻ + 1/2O₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Mg⁺(g) → Mg²⁺(g) + e⁻", "value": 1451, "species": "Mg²⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "Mg²⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "Mg²⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "Mg²⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Mg²⁺(g) + O²⁻(g) → MgO(s)", "value": -3791, "species": "Mg²⁺(g) + O²⁻(g) → MgO(s)"},
        ]
    },
    "CaCl2": {
        "title": "Born-Haber Cycle for Calcium Chloride (CaCl₂)",
        "overall_reaction": "Ca(s) + Cl₂(g) → CaCl₂(s)",
        "enthalpy_formation": -796,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + Cl₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "Cl₂(g) → 2Cl(g)", "value": 243, "species": "Ca²⁺(g) + 2e⁻ + 2Cl(g)"},
            {"name": "First Electron Affinity (x2)", "symbol": "ΔH_EA", "equation": "2Cl(g) + 2e⁻ → 2Cl⁻(g)", "value": -698, "species": "Ca²⁺(g) + 2Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + 2Cl⁻(g) → CaCl₂(s)", "value": -2254, "species": "CaCl₂(s)"},
        ]
    },
    "Na2O": {
        "title": "Born-Haber Cycle for Sodium Oxide (Na₂O)",
        "overall_reaction": "2Na(s) + 1/2O₂(g) → Na₂O(s)",
        "enthalpy_formation": -414,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation) (x2)", "symbol": "ΔH_sub", "equation": "2Na(s) → 2Na(g)", "value": 214, "species": "2Na(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy (x2)", "symbol": "ΔH_ion", "equation": "2Na(g) → 2Na⁺(g) + 2e⁻", "value": 992, "species": "2Na⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "2Na⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "2Na⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "2Na⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "2Na⁺(g) + O²⁻(g) → Na₂O(s)", "value": -2472, "species": "Na₂O(s)"},
        ]
    },
    "CaBr2": {
        "title": "Born-Haber Cycle for Calcium Bromide (CaBr₂)",
        "overall_reaction": "Ca(s) + Br₂(l) → CaBr₂(s)",
        "enthalpy_formation": -675,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + Br₂(l)"},
            {"name": "Enthalpy of Vaporization (Bromine)", "symbol": "ΔH_vap", "equation": "Br₂(l) → Br₂(g)", "value": 31, "species": "Ca(g) + Br₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + Br₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + Br₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "Br₂(g) → 2Br(g)", "value": 193, "species": "Ca²⁺(g) + 2e⁻ + 2Br(g)"},
            {"name": "First Electron Affinity (x2)", "symbol": "ΔH_EA", "equation": "2Br(g) + 2e⁻ → 2Br⁻(g)", "value": -650, "species": "Ca²⁺(g) + 2Br⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + 2Br⁻(g) → CaBr₂(s)", "value": -2131, "species": "CaBr₂(s)"},
        ]
    },
    "CaO": {
        "title": "Born-Haber Cycle for Calcium Oxide (CaO)",
        "overall_reaction": "Ca(s) + 1/2O₂(g) → CaO(s)",
        "enthalpy_formation": -635,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + 1/2O₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "Ca²⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "Ca²⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "Ca²⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + O²⁻(g) → CaO(s)", "value": -3340, "species": "CaO(s)"},
        ]
    },
    "AlCl3": {
        "title": "Born-Haber Cycle for Aluminum Chloride (AlCl₃)",
        "overall_reaction": "Al(s) + 3/2Cl₂(g) → AlCl₃(s)",
        "enthalpy_formation": -704,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Al(s) → Al(g)", "value": 330, "species": "Al(g) + 3/2Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Al(g) → Al⁺(g) + e⁻", "value": 577, "species": "Al⁺(g) + e⁻ + 3/2Cl₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Al⁺(g) → Al²⁺(g) + e⁻", "value": 1817, "species": "Al²⁺(g) + 2e⁻ + 3/2Cl₂(g)"},
            {"name": "Third Ionization Energy", "symbol": "ΔH_ion3", "equation": "Al²⁺(g) → Al³⁺(g) + e⁻", "value": 2745, "species": "Al³⁺(g) + 3e⁻ + 3/2Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "3/2Cl₂(g) → 3Cl(g)", "value": 364.5, "species": "Al³⁺(g) + 3e⁻ + 3Cl(g)"},
            {"name": "First Electron Affinity (x3)", "symbol": "ΔH_EA", "equation": "3Cl(g) + 3e⁻ → 3Cl⁻(g)", "value": -1047, "species": "Al³⁺(g) + 3Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Al³⁺(g) + 3Cl⁻(g) → AlCl₃(s)", "value": -5490.5, "species": "AlCl₃(s)"},
        ]
    }
}

# Define conceptual questions
CONCEPTUAL_QUESTIONS = [
    {
        "question": "Which of the following factors has the greatest influence on the magnitude of lattice enthalpy?",
        "options": ["Ionic radius", "Ionic charge", "Electronegativity", "Bond order"],
        "answer": "Ionic charge",
        "explanation": "Lattice enthalpy is directly proportional to the product of the ionic charges and inversely proportional to the sum of the ionic radii ($$E \\propto \\frac{q_1q_2}{r_0}$$). Because charge values are squared, they have a much greater impact on the magnitude of lattice enthalpy than ionic radii."
    },
    {
        "question": "According to Fajans' rules, which of the following compounds has the greatest covalent character?",
        "options": ["LiF", "LiI", "KF", "KI"],
        "answer": "LiI",
        "explanation": "Fajans' rules state that covalent character increases with a small, highly charged cation and a large, polarizable anion. Li⁺ is a smaller cation than K⁺, and I⁻ is a larger and more polarizable anion than F⁻. Therefore, LiI has the most covalent character among the options."
    },
    {
        "question": "A larger ionic charge on the cation will lead to a **____________** lattice enthalpy.",
        "options": ["less exothermic", "more exothermic", "less endothermic", "more endothermic"],
        "answer": "more exothermic",
        "explanation": "A larger ionic charge leads to a stronger electrostatic attraction between the ions, releasing more energy when the lattice is formed. This results in a more exothermic (more negative) lattice enthalpy."
    },
    {
        "question": "Which of the following would be expected to have the most exothermic lattice enthalpy?",
        "options": ["NaF", "MgO", "LiF", "NaCl"],
        "answer": "MgO",
        "explanation": "Lattice enthalpy is determined primarily by ionic charge and size. While LiF has smaller ions than NaF, MgO has much higher ionic charges (+2 and -2) compared to the others (+1 and -1). The effect of charge is greater than the effect of size, making MgO's lattice enthalpy significantly more exothermic."
    },
]

# Initialize session state for the app
if 'current_compound' not in st.session_state:
    st.session_state.current_compound = "NaCl"
if 'step_index' not in st.session_state:
    st.session_state.step_index = 0
if 'show_all' not in st.session_state:
    st.session_state.show_all = False
if 'quiz_answer' not in st.sess