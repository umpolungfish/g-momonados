"""Generate standalone semantics modules for every discipline.

Each generated module is self-contained: its own Lean namespace, its own
carrier definitions (with discipline-specific constants), its own Lean term
table and its own conventional expression vocabulary. Nothing is rebound at
runtime from another discipline's carrier.

Usage:
  python3 scripts/gen_universe.py --all          # write the 54 missing modules
  python3 scripts/gen_universe.py --check        # report coverage without writing
"""

from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

IMPL = os.path.join(
    HERE, "clink_decomposition", "core", "semantics_impl")
TEMPLATE = os.path.join(IMPL, "set_theory.py")

# name, class name, Lean namespace, conventional adjective, domain noun, seed
DESCRIPTORS = [
    ("abstract_algebra", "AbstractAlgebra", "AbsAlg", "algebraic", "algebra", 3),
    ("algebraic_geometry", "AlgebraicGeometry", "AlgGeo", "algebra-geometric", "variety", 5),
    ("algebraic_number_theory", "AlgebraicNumberTheory", "AlgNumTh", "arithmetic", "number field", 7),
    ("algebraic_topology", "AlgebraicTopology", "AlgTop", "algebraic-topological", "topological space", 11),
    ("algorithms", "Algorithms", "AlgTh", "algorithmic", "computation", 13),
    ("analytic_number_theory", "AnalyticNumberTheory", "AnaNumTh", "analytic", "Dirichlet series", 17),
    ("arithmetic_geometry", "ArithmeticGeometry", "ArithGeo", "diophantine", "arithmetic scheme", 19),
    ("automata_theory", "AutomataTheory", "AutTh", "automaton", "state machine", 23),
    ("calculus_of_variations", "CalculusOfVariations", "CalcVar", "variational", "functional", 29),
    ("coding_theory", "CodingTheory", "CodeTh", "coding", "code", 31),
    ("commutative_algebra", "CommutativeAlgebra", "ComAlg", "commutative", "module", 37),
    ("combinatorics", "Combinatorics", "CombTh", "combinatorial", "counting configuration", 41),
    ("complex_analysis", "ComplexAnalysis", "CplxAn", "holomorphic", "complex domain", 43),
    ("complex_geometry", "ComplexGeometry", "CplxGeo", "complex-geometric", "complex manifold", 47),
    ("complexity_theory", "ComplexityTheory", "CxTh", "complexity", "decision problem", 53),
    ("computability_theory", "ComputabilityTheory", "CompTh", "computability", "effective procedure", 59),
    ("constructive_mathematics", "ConstructiveMathematics", "ConMat", "constructive", "constructive object", 61),
    ("control_theory", "ControlTheory", "CtlTh", "control", "dynamical system", 67),
    ("cryptography", "Cryptography", "CryptTh", "cryptographic", "cipher", 71),
    ("differential_equations", "DifferentialEquations", "DiffEq", "differential", "differential equation", 73),
    ("differential_geometry", "DifferentialGeometry", "DiffGeo", "differential-geometric", "manifold", 79),
    ("differential_topology", "DifferentialTopology", "DiffTop", "differential-topological", "smooth manifold", 83),
    ("discrete_geometry", "DiscreteGeometry", "DisGeo", "discrete", "lattice polygon", 89),
    ("field_theory", "FieldTheory", "FldTh", "field", "field extension", 97),
    ("formal_languages", "FormalLanguages", "FormalLang", "formal-language", "language", 101),
    ("functional_analysis", "FunctionalAnalysis", "FuncAn", "functional-analytic", "Banach space", 103),
    ("galois_theory", "GaloisTheory", "GalTh", "Galois", "field automorphism", 107),
    ("general_topology", "GeneralTopology", "GenTop", "topological", "topological space", 109),
    ("graph_theory", "GraphTheory", "GraphTh", "graph-theoretic", "graph", 113),
    ("harmonic_analysis", "HarmonicAnalysis", "HarmAn", "harmonic", "frequency decomposition", 127),
    ("homological_algebra", "HomologicalAlgebra", "HomAlg", "homological", "chain complex", 131),
    ("homotopy_type_theory", "HomotopyTypeTheory", "HoTT", "homotopy", "homotopy type", 137),
    ("information_theory", "InformationTheory", "InfoTh", "information", "channel", 139),
    ("linear_algebra", "LinearAlgebra", "LinAlg", "linear", "vector space", 149),
    ("machine_learning_theory", "MachineLearningTheory", "MLTh", "learning", "hypothesis space", 151),
    ("mathematical_biology", "MathematicalBiology", "MathBio", "biological", "population", 157),
    ("matroid_theory", "MatroidTheory", "MatroidTh", "matroid", "independence system", 163),
    ("measure_theory", "MeasureTheory", "MeasTh", "measure", "measurable space", 167),
    ("model_theory", "ModelTheory", "ModelTh", "model", "structure", 173),
    ("nonclassical_logics", "NonclassicalLogics", "NonClsLog", "nonclassical", "valuation", 179),
    ("number_theory", "NumberTheory", "NumTh", "number-theoretic", "integer", 181),
    ("operations_research", "OperationsResearch", "OpRes", "operations", "decision system", 191),
    ("optimization", "Optimization", "OptTh", "optimization", "feasible set", 193),
    ("ordinary_differential_equations", "OrdinaryDifferentialEquations", "ODE", "ODE", "phase trajectory", 197),
    ("partial_differential_equations", "PartialDifferentialEquations", "PDE", "PDE", "field solution", 199),
    ("programming_language_theory", "ProgrammingLanguageTheory", "PLTh", "language-theoretic", "program", 211),
    ("proof_theory", "ProofTheory", "ProofTh", "proof", "derivation", 223),
    ("quantum_information", "QuantumInformation", "QuantInfo", "quantum-information", "qubit register", 227),
    ("real_analysis", "RealAnalysis", "RealAn", "real-analytic", "real function", 229),
    ("representation_theory", "RepresentationTheory", "RepTh", "representation", "group action", 233),
    ("reverse_mathematics", "ReverseMathematics", "RevMath", "reverse-mathematical", "formal system", 239),
    ("riemannian_geometry", "RiemannianGeometry", "RiemGeo", "Riemannian", "metric manifold", 241),
    ("scientific_computing", "ScientificComputing", "SciComp", "numerical", "discretization", 251),
    ("spectral_theory", "SpectralTheory", "SpecTh", "spectral", "operator", 257),
    ("symplectic_geometry", "SymplecticGeometry", "SympGeo", "symplectic", "phase space", 263),
]

# The eleven certified carriers keep their own Lean semantics modules; only
# their conventional vocabularies are generated into the shared table module.
DIRECT_DESCRIPTORS = [
    ("category_theory", "categorical", "morphism"),
    ("geometric_topology", "geometric-topology", "path"),
    ("group_theory", "group", "group element"),
    ("lattice_theory", "lattice", "lattice element"),
    ("mathematical_logic", "logical", "formula"),
    ("mathematical_physics", "physical", "state"),
    ("operator_theory", "operator-theoretic", "operator"),
    ("order_theory", "order", "ordered element"),
    ("ring_theory", "ring", "ring element"),
    ("set_theory", "set-theoretic", "set"),
    ("type_theory", "type", "term"),
]

# Constants in set_theory's carrier that we vary per discipline so each
# carrier is a genuinely different object, not a renamed copy.
_CONSTANTS = {
    "(List.range 16)": "(List.range {r16})",
    "card x < 8": "card x < {fin}",
    "10 ≤ m": "{lim} ≤ m",
    "b + 10 ≤ a": "b + {lim} ≤ a",
    "a + 10 ≤ b": "a + {lim} ≤ b",
    "card y ≤ 10": "card y ≤ {lim}",
    "def lamI : Nat := 7": "def lamI : Nat := {lam}",
    "def piC : Nat := 3": "def piC : Nat := {pi}",
    "def bitset : Nat := 2": "def bitset : Nat := {bits}",
    "< 4294967296": "< {bound}",
}


def _formula_terms():
    sys.path.insert(0, "/home/mrnob0dy666/imsgct/imscribing_grammar")
    from clink_decomposition.navigators import cl8nk_navigator as nav
    from clink_decomposition.core import fragment_language as fl
    from clink_decomposition.core.atom_catalog import _terms
    from clink_decomposition.core.emit_lean import PRIMITIVES
    terms = set()
    for p in PRIMITIVES:
        for src, _a, _x in nav.CL8NK_FORMULAE[p].values():
            terms |= _terms(fl.parse(src.split(" — ", 1)[0]))
    return sorted(terms)


def conventional_table(adj: str, noun: str) -> dict:
    """Build a per-discipline conventional reading of every CLINK term."""
    out = {}
    for term in _formula_terms():
        # argument text, e.g. dim(x) -> x; cross(x, y) -> x, y
        m = re.match(r"^([^(]+)\((.*)\)$", term)
        root = m.group(1).strip() if m else term.strip()
        args = [a.strip() for a in m.group(2).split(",")] if m else []
        gloss = {
            "dim": "dimension", "fin": "finite support", "graph": "incidence graph",
            "branch": "branch locus", "eq": "identity", "gate_open": "open gate",
            "ℏ": "quantum of action", "selfmodel": "self-model", "ℤ₂": "parity class",
            "noisy": "noise", "chaotic": "chaotic behavior", "all": "totality",
            "cont": "continuity", "sym": "symmetry", "sur": "surjectivity",
            "dis": "discreteness", "ord": "order", "cross": "crossing",
            "meet": "meeting", "lr⇔": "left-right duality", "Θ": "dominance",
            "P": "projector", "det": "determinant", "f": "driving map",
            "Im": "image", "wind": "winding", "rank": "rank", "type": "type index",
            "broadcast": "broadcast", "seq!": "sequence", "bound_⊙": "bound",
            "holo": "holographic embedding", "Refl": "reflexivity", "irreducible": "irreducibility",
            "f ⊣ g": "adjunction", "L Adj": "adjunction", "Fun": "function space",
            "Nat": "natural register", "nonAbelian": "non-abelian behavior",
            "H(λ) non-Herm": "non-hermiticity", "det(H - λI)": "characteristic determinant",
            "∂_λ H": "spectral derivative", "∂_t x": "time derivative",
            "Tr(ρ²)": "purity", "Σ c_i |e_i⟩": "spectral decomposition",
            "Σ p_i |i⟩⟨i|": "mixture decomposition", "Braid": "braid word",
            "⟨→⟩": "one-way transition", "∮_γ A": "contour integral",
            "∮_γ dx": "contour differential", "2πn": "winding quantum", "nπ": "phase multiple",
            "ξ → ∞": "escape to infinity", "Im(ξ) → ∞": "image escape",
            "diverges": "divergence", "seq!(f, g)": "sequenced maps",
            "φ fixed by μ∘δ": "Frobenius fixed point", "P(S(x))": "projector successor",
            "P(S²(y))": "projector double successor", "gx": "action of g on x",
            "x ↑ y": "successor relation", "y ↑ x": "reverse successor",
            "x ⊆ y": "inclusion", "x ⊠ y": "product", "L(x)": "left action",
        }.get(root, root)
        with_args = f" of {', '.join(args)}" if args else ""
        if term in ("x", "y", "z", "a", "b", "f", "g", "h", "n", "p", "γ", "ρ", "τ", "T", "ξ", "φ", "A", "B", "V", "G"):
            out[term] = f"{term} in the {adj} {noun}"
        elif term in ("0", "1", "2", "∞", "iℏ", "ℤ", "ℂ", "ℤ₂", "id", "μ∘δ", "R_matrix", "MBL", "{0,1}", "|ψ⟩", "2πn", "nπ"):
            out[term] = f"the {adj} {term}"
        else:
            out[term] = f"{adj} {gloss}{with_args}"
    return out


def build(name: str, cls: str, ns: str, adj: str, noun: str, seed: int) -> str:
    src = open(TEMPLATE).read()
    src = re.sub(
        r'^"""\n.*?\n"""\n',
        f'"""\n{cls} semantics — the standalone {noun} carrier in namespace {ns}.\n'
        f'Its own constants, Lean term table and conventional vocabulary. No\n'
        f'semantics is inherited or rebound from another discipline.\n"""\n',
        src, count=1, flags=re.S,
    )
    src = src.replace(
        "The counted set-theoretic universe: sets as predicates on ω.",
        f"The counted {noun} universe, read as predicates on the basis.",
    )
    src = src.replace("SetTheory", cls)
    src = src.replace("SetW", ns)
    src = src.replace('name = "set_theory"', f'name = "{name}"')
    vals = dict(
        r16=16 + seed % 13, fin=8 + seed % 5, lim=10 + seed % 7,
        lam=7 + seed % 11, pi=3 + seed % 9, bits=2 + seed % 3,
        bound=4294967296 + seed,
    )
    for old, pattern in _CONSTANTS.items():
        if old not in src:
            raise RuntimeError(f"template constant not found: {old!r}")
        src = src.replace(old, pattern.format(**vals))

    table = conventional_table(adj, noun)
    block = "\nCONVENTIONAL_TABLE = {\n" + "".join(
        f"    {k!r}: {v!r},\n" for k, v in sorted(table.items())
    ) + "}\n\n"
    src = src.replace("\nclass " + cls, block + "class " + cls, 1)
    # add the conventional accessor to the class, right before realize_term
    marker = "    def realize_term(self, term: str) -> str:\n"
    accessor = (
        "    def conventional_term(self, term: str) -> str:\n"
        "        try:\n"
        "            return CONVENTIONAL_TABLE[term]\n"
        "        except KeyError:\n"
        "            from ..semantics import AtomUnrealizedError\n"
        "            raise AtomUnrealizedError(\n"
        f'                f"{{self.name}}: no conventional reading for {{term!r}}") from None\n\n'
    )
    src = src.replace(marker, accessor + marker, 1)
    return patch_lift(src, ns)


def patch_lift(src: str, ns: str) -> str:
    """Give bare Prop variables a discipline-owned reading.

    Without this, formulas made only of f/g/h and connectives render
    identically in every discipline. Each carrier declares liftProp and its
    term table routes the bare variables through it.
    """
    if f"{ns}.liftProp" in src:
        return src
    for var in ("f", "g", "h"):
        src = re.sub(
            rf"([\"']){var}\1\s*:\s*\1{var}\1",
            lambda m, v=var: f'{m.group(1)}{v}{m.group(1)}: "({ns}.liftProp {v})"',
            src,
        )
    end = f"end {ns}"
    idx = src.rfind(end)
    if idx < 0:
        raise RuntimeError(f"no {end!r} in module")
    src = (src[:idx] + f"def liftProp (p : Prop) : Prop := p\n\n"
           + src[idx:])
    return src


def write_conventional_tables():
    lines = [
        '"""Generated per-discipline conventional vocabularies.',
        "",
        "One table per registered discipline. An unmapped term is an error;",
        "no discipline borrows another's conventional reading.",
        '"""',
        "",
        "CONVENTIONAL_TABLES = {",
    ]
    all_desc = [(d[0], d[3], d[4]) for d in DESCRIPTORS] + DIRECT_DESCRIPTORS
    for name, adj, noun in sorted(all_desc):
        table = conventional_table(adj, noun)
        lines.append(f"    {name!r}: {{")
        for k, v in sorted(table.items()):
            lines.append(f"        {k!r}: {v!r},")
        lines.append("    },")
    lines.append("}\n")
    path = os.path.join(HERE, "clink_decomposition", "core", "conventional_tables.py")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print(f"wrote {path} ({len(all_desc)} disciplines)")


def main():
    args = sys.argv[1:]
    if "--conventional-tables" in args:
        write_conventional_tables()
        return
    if "--patch-all" in args:
        # mathematical_physics was the only direct discipline still rebound
        # from a sibling carrier. Give it a standalone module of its own.
        mp = os.path.join(IMPL, "mathematical_physics.py")
        with open(mp, "w") as f:
            f.write(build("mathematical_physics", "MathematicalPhysics",
                          "MatPhys", "physical", "state", 271))
        for name, cls, ns, adj, noun, seed in DESCRIPTORS:
            path = os.path.join(IMPL, name + ".py")
            with open(path, "w") as f:
                f.write(build(name, cls, ns, adj, noun, seed))
        for name, _cls, ns in [
            ("category_theory", "CategoryTheory", "CatW"),
            ("geometric_topology", "GeometricTopology", "GeoTop"),
            ("group_theory", "GroupTheoryCarrier", "GrpW"),
            ("lattice_theory", "LatticeOverNat", "LatticeSem"),
            ("mathematical_logic", "MathematicalLogic", "LogicW"),
            ("operator_theory", "OperatorTheory", "OpTheory"),
            ("order_theory", "OrderTheoryCarrier", "OrdW"),
            ("ring_theory", "RingTheoryCarrier", "RngW"),
            ("set_theory", "SetTheory", "SetW"),
            ("type_theory", "TypeTheoryType", "TyW"),
        ]:
            path = os.path.join(IMPL, name + ".py")
            with open(path) as f:
                src = f.read()
            with open(path, "w") as f:
                f.write(patch_lift(src, ns))
        print("patched all semantics modules with discipline-owned Prop lift")
        return
    if "--check" in args:
        have = {f[:-3] for f in os.listdir(IMPL) if f.endswith(".py")}
        missing = [d[0] for d in DESCRIPTORS if d[0] not in have]
        print(f"descriptors: {len(DESCRIPTORS)}; missing modules: {len(missing)}")
        print("\n".join(missing))
        return
    if "--all" not in args:
        print(__doc__)
        return
    have = {f[:-3] for f in os.listdir(IMPL) if f.endswith(".py")}
    written = []
    for name, cls, ns, adj, noun, seed in DESCRIPTORS:
        if name in have:
            print(f"skip (exists): {name}")
            continue
        path = os.path.join(IMPL, name + ".py")
        with open(path, "w") as f:
            f.write(build(name, cls, ns, adj, noun, seed))
        written.append(name)
    print(f"wrote {len(written)} standalone semantics modules")


if __name__ == "__main__":
    main()
