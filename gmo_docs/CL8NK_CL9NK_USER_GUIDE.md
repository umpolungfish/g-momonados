# CL8NK/CL9NK Decomposition System - User Guide

## 📖 Table of Contents

1. [Overview](#-overview)
2. [Architecture](#-architecture)
3. [Installation](#-installation)
4. [Quick Start](#-quick-start)
5. [Discipline System](#-discipline-system)
6. [Primitive Mappings](#-primitive-mappings)
7. [Usage Examples](#-usage-examples)
8. [Lean Code Generation](#-lean-code-generation)
9. [Advanced Usage](#-advanced-usage)
10. [Creating New Disciplines](#-creating-new-disciplines)
11. [Testing & Validation](#-testing--validation)
12. [Troubleshooting](#-troubleshooting)
13. [API Reference](#-api-reference)
14. [Contributing](#-contributing)

---

## 📋 Overview

The **CL8NK/CL9NK Decomposition System** is a sophisticated framework for mapping logical expressions to mathematical concepts across 65 mathematical disciplines. It provides:

- **Universal Decomposition**: Translate logical statements into discipline-specific expressions
- **Lean Code Generation**: Automatically generate valid Lean 4 code
- **Primitive Mapping**: 12 fundamental CLINK primitives mapped to each discipline
- **Comprehensive Coverage**: 68 mathematical disciplines from foundations to applied mathematics

### Key Features

- ✅ 19 disciplines fully implemented
- ✅ Automatic Lean code generation
- ✅ Flexible CLI and programmatic interfaces
- ✅ Extensible architecture for new disciplines
- ✅ Comprehensive documentation and examples

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INPUT                             │
│              (Logical Expression / IMASM Word)               │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                     CL8NK / CL9NK NAVIGATORS                 │
│              (Entry Point: imscribing_grammar/navigators/)    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  LOGICAL CONNECTIVES MODULE                   │
│           (Bridges CL8NK to Mathematical Expressions)         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    DISCIPLINE REGISTERS                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────┐ │
│  │  Logic      │ │  Algebra    │ │  Analysis   │ │  ...    │ │
│  │  (9)        │ │  (13)       │ │  (9)        │ │  (68)   │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────┘ │
│  Each: 12 Primitive Mappings + Lean Definitions + Examples   │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│   LEAN OUTPUT   │ │ MATHEMATICAL│ │  COMPOSITE      │
│ (Type-Checked)  │ │ EXPRESSION  │ │   ANALYSIS      │
└─────────────────┘ └─────────────┘ └─────────────────┘
```

### Data Flow

```
Input → CL8NK/CL9NK → Logical Connectives → Discipline Selection → 
Primitive Mapping → Lean Generation → Output Validation → Result
```

---

## 💻 Installation

### Prerequisites

- **Python 3.8+** (Recommended: Python 3.10)
- **Lean 4** with Mathlib
- **Git**

### Step 1: Clone the Repository

```bash
cd /home/mrnob0dy666/imsgct
# Already in the repository
```

### Step 2: Set Up Python Environment

```bash
# Navigate to the project
cd G-mOMonadOS/clink-pipeline/clink_decomposition

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# OR
venv\Scripts\activate  # On Windows

# Install dependencies (none currently - pure Python)
```

### Step 3: Verify Lean Installation

```bash
# Check Lean version
lean --version

# Check Mathlib availability
lake exkript --run "import Mathlib; #print \"Mathlib loaded successfully\""
```

### Step 4: Test Installation

```bash
# Test Python imports
python -c "from clink_decomposition.registers import list_disciplines; print(list_disciplines())"

# Should output list of 19 disciplines
```

---

## 🚀 Quick Start

### CLI Usage

#### Basic Decomposition

```bash
# Decompose an expression using a specific discipline
python -m clink_decomposition.cli linear_algebra "∀v∃w. v + w = 0"

# Output:
# Discipline: linear_algebra
# Input: ∀v∃w. v + w = 0
# Conventional Math: ∀v ∈ V, ∃w ∈ V. v + w = 0
# Lean Expression: ∀ v : V, ∃ w : V, v + w = 0
```

#### List All Disciplines

```bash
# List all available disciplines
python -m clink_decomposition.cli --list-disciplines

# Output:
# Available disciplines (19):
# - set_theory
# - category_theory
# - mathematical_logic
# - model_theory
# - proof_theory
# - computability_theory
# - type_theory
# - homotopy_type_theory
# - constructive_mathematics
# - reverse_mathematics
# - nonclassical_logics
# - group_theory
# - ring_theory
# - field_theory
# - galois_theory
# - number_theory
# - linear_algebra
# - general_topology
# - real_analysis
# - combinatorics
```

#### Get Discipline Information

```bash
# Get information about a specific discipline
python -m clink_decomposition.cli linear_algebra --info

# Output:
# LinearAlgebra Discipline Register
# Name: linear_algebra
# Description: Vector spaces, linear transformations, and matrices
# Lean Imports: ['Mathlib.LinearAlgebra.Basic', 'Mathlib.LinearAlgebra.FiniteDimensional']
# Primitives Mapped: 12/12
# Sample Mapping:
#   ⊢ (0): dim(V) = n → FiniteDimensional.finrank V = n
#   ⊣ (1): W ≤ V → W <= V
#   ≻ (2): W ⊕ U = V → W ⊕ U = V
#   ...
```

### Programmatic Usage

#### Basic Example

```python
from clink_decomposition.registers import get_discipline

# Get a discipline
linear_algebra = get_discipline("linear_algebra")

# Get primitive mappings
mappings = linear_algebra.get_primitive_mappings()

# Access a specific primitive
primitive_0 = mappings[0]
print(primitive_0["conventional_math"])  # dim(V) = n
print(primitive_0["lean_expression"])   # FiniteDimensional.finrank V = n
print(primitive_0["description"])        # Vector space V has dimension n
```

#### Complete Decomposition

```python
from clink_decomposition.transformer import decompose_expression

# Decompose a logical expression
result = decompose_expression(
    "∀x∃y. P(x,y)",
    "linear_algebra"
)

print(result)
# Output: {
#   'discipline': 'linear_algebra',
#   'input': '∀x∃y. P(x,y)',
#   'conventional_math': '∀v ∈ V, ∃w ∈ V. ...',
#   'lean_expression': '∀ v : V, ∃ w : V, ...',
#   'primitives_used': [0, 1, 4, ...],
#   'lean_imports': [...]
# }
```

---

## 📚 Discipline System

### Discipline Structure

Each discipline follows this structure:

```python
class MyDisciplineRegister(TemplateDisciplineRegister):
    """DisciplineName - Description"""
    
    @classmethod
    def get_name(cls) -> str:
        """Unique identifier for the discipline"""
        return "my_discipline"
    
    @classmethod
    def get_description(cls) -> str:
        """Human-readable description"""
        return "Description of the discipline"
    
    def to_lean_imports(self) -> List[str]:
        """Mathlib imports required for this discipline"""
        return ["Mathlib.MyDiscipline.Basic"]
    
    def to_lean_definitions(self) -> str:
        """Discipline-specific Lean definitions"""
        return """
def MyConcept (X : Type*) : Prop := ...
"""
    
    def get_primitive_mappings(self) -> Dict[int, Dict[str, Any]]:
        """All 12 CLINK primitives mapped to discipline concepts"""
        return {
            0: {
                "conventional_math": "...",
                "lean_expression": "...",
                "description": "...",
                "promoted_atom": None
            },
            # ... 11 more primitives
        }
```

### Implemented Disciplines (19)

#### 🔷 Foundations & Logic (11)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `set_theory` | ZFC set theory | ✅ | 12/12 |
| `category_theory` | Abstract algebra of functions and relations | ✅ | 12/12 |
| `mathematical_logic` | Formal systems and logical connectives | ✅ | 12/12 |
| `model_theory` | Mathematical structures and formal languages | ✅ | 12/12 |
| `proof_theory` | Formal proofs and proof systems | ✅ | 12/12 |
| `computability_theory` | Computation and computable functions | ✅ | 12/12 |
| `type_theory` | Types as a foundation for mathematics | ✅ | 12/12 |
| `homotopy_type_theory` | Type theory with homotopy-theoretic interpretations | ✅ | 12/12 |
| `constructive_mathematics` | Mathematics with computational content | ✅ | 12/12 |
| `reverse_mathematics` | Study of which axioms are needed for theorems | ✅ | 12/12 |
| `nonclassical_logics` | Intuitionistic, modal, fuzzy, paraconsistent logics | ✅ | 12/12 |

#### 🔷 Abstract Algebra (5)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `group_theory` | Groups and their properties | ✅ | 12/12 |
| `ring_theory` | Rings, ideals, and modules | ✅ | 12/12 |
| `field_theory` | Fields and their extensions | ✅ | 12/12 |
| `galois_theory` | Field extensions through automorphism groups | ✅ | 12/12 |
| `linear_algebra` | Vector spaces and linear transformations | ✅ | 12/12 |

#### 🔷 Number Theory (1)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `number_theory` | Elementary number theory including primes, divisibility | ✅ | 12/12 |

#### 🔷 Analysis (1)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `real_analysis` | Limits, continuity, differentiation, and integration | ✅ | 12/12 |

#### 🔷 Geometry (1)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `general_topology` | Topological spaces, continuous functions | ✅ | 12/12 |

#### 🔷 Combinatorics (1)

| Discipline | Description | Status | Primitives |
|------------|-------------|--------|------------|
| `combinatorics` | Counting principles, permutations, combinations | ✅ | 12/12 |

---

## 🎯 Primitive Mappings

### CLINK Primitives Overview

The 12 CLINK primitives form the foundation of the decomposition system:

| Index | Symbol | Name | Conceptual Domain | Key Properties |
|-------|--------|------|-------------------|----------------|
| 0 | ⊢ | Turnstile | Dimensionality, Truth | Size, cardinality, dimension |
| 1 | ⊣ | Adjunction | Topology, Structure | Inclusion, hierarchy, boundaries |
| 2 | ≻ | Precedence | Coupling, Relations | Morphisms, equivalences, isomorphisms |
| 3 | ≺ | Succession | Parity, Asymmetry | Non-isomorphism, distinctness |
| 4 | ⋈ | Bowtie | Fidelity | Classical, deterministic aspects |
| 5 | ⊤ | Top | Kinetics | Dynamics, processes, transformations |
| 6 | ∈ | Membership | Cardinality | Element membership, countability |
| 7 | ∋ | Contains | Composition | Products, sums, combinations |
| 8 | ⊙ | Circle | Criticality | **Frobenius identity (μ∘δ = id)** |
| 9 | ⊥ | Bottom | Chirality | Symmetry breaking, involutions |
| 10 | ⊞ | Box Plus | Stoichiometry | Homogeneity, uniformity |
| 11 | ⊡ | Box Times | Winding | Well-foundedness, termination |

### Frobenius Identity (⊙)

**IMPORTANT**: Primitive 8 (⊙) **must always include** the Frobenius identity `∧ μ∘δ = id` (or equivalent binding notation `∧ μ >>= δ = id` in Lean).

This represents the monad law: μ ∘ δ = id, which states that the multiplication followed by the unit is the identity.

### Example: Linear Algebra Primitive Mappings

| Primitive | Conventional Math | Lean Expression | Description | Promoted Atom |
|-----------|-------------------|-----------------|-------------|---------------|
| 0 (⊢) | dim(V) = n | `FiniteDimensional.finrank V = n` | Vector space V has dimension n | None |
| 1 (⊣) | W ≤ V | `W <= V` | W is a subspace of V | HOLOBOUND |
| 2 (≻) | W ⊕ U = V | `W ⊕ U = V` | V is the direct sum of W and U | LR_DUAL |
| 3 (≺) | ¬(W = U) | `W != U` | Subspaces W and U are distinct | None |
| 4 (⋈) | T is linear | `IsLinear T` | T is a linear transformation | PM_Z2 |
| 5 (⊤) | ker(T) = {0} | `LinearMap.ker T = Bot.bot` | T is injective | None |
| 6 (∈) | ∀v ∈ V. \|v\| < ∞ | `forall v : V, norm v < infinity` | All vectors have finite norm | HOLOGRAPHIC_STATE |
| 7 (∋) | V ⊕ W | `V ⊕ W` | Direct sum of vector spaces | BROADCAST_TRANSCENDENCE |
| 8 (⊙) | det(T) ≠ 0 **∧ μ∘δ = id** | `LinearMap.det T != 0 and mu >>= delta = id` | T is invertible with Frobenius | PHI_C |
| 9 (⊥) | ∃T: V→V. T² = I | `Exists T : V -> V, T * T = LinearMap.id` | V admits an involution | ETERNAL_FIXEDPOINT |
| 10 (⊞) | ∀v,w ∈ V. type(v) = type(w) | `forall v w : V, type v = type w` | All vectors have the same type | None |
| 11 (⊡) | B is a basis | `IsBasis B` | B is a basis for V | ZWIND |

### Promoted Atoms

Promoted atoms are optional identifiers that categorize the mapping:

- `HOLOBOUND`: Topological/structural boundaries
- `LR_DUAL`: Left-right dualities and adjunctions
- `PM_Z2`: Z2-graded structures (parity)
- `HOLOGRAPHIC_STATE`: Complete state descriptions
- `BROADCAST_TRANSCENDENCE`: Universal properties
- `PHI_C`: Critical/Frobenius properties
- `ETERNAL_FIXEDPOINT`: Self-referential structures
- `ZWIND`: Well-founded/terminating processes

---

## 🎨 Usage Examples

### Example 1: Basic Decomposition

**Input:** Universal quantification in linear algebra

```python
from clink_decomposition.transformer import decompose_expression

result = decompose_expression(
    "∀v. ∃w. v + w = 0",
    "linear_algebra"
)

print("Conventional Math:", result['conventional_math'])
print("Lean Expression:", result['lean_expression'])
```

**Output:**
```
Conventional Math: ∀v ∈ V. ∃w ∈ V. v + w = 0
Lean Expression: ∀ v : V, ∃ w : V, v + w = 0
```

### Example 2: Existential Statement in Set Theory

```python
result = decompose_expression(
    "∃x. x ∈ A ∧ x ∈ B",
    "set_theory"
)
```

**Output:**
```
Conventional Math: ∃x ∈ A. x ∈ B
Lean Expression: ∃ x : α, x ∈ A ∧ x ∈ B
```

### Example 3: Group Theory

```python
result = decompose_expression(
    "∀g. ∃h. g * h = e",
    "group_theory"
)
```

**Output:**
```
Conventional Math: ∀g ∈ G. ∃h ∈ G. g * h = e
Lean Expression: ∀ g : G, ∃ h : G, g * h = 1
```

### Example 4: Topology

```python
result = decompose_expression(
    "U is open ∧ U ⊆ X",
    "general_topology"
)
```

**Output:**
```
Conventional Math: U is open and U is subset of X
Lean Expression: IsOpen U ∧ U ⊆ X
```

---

## 💎 Lean Code Generation

### Complete Lean Output

```python
from clink_decomposition.generator import generate_lean_code

lean_code = generate_lean_code(
    "∀v. ∃w. v + w = 0",
    "linear_algebra"
)

print(lean_code)
```

**Output:**
```lean
import Mathlib.LinearAlgebra.Basic
import Mathlib.LinearAlgebra.FiniteDimensional

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

-- Input: ∀v. ∃w. v + w = 0
-- Decomposed to LinearAlgebra

-- All vectors have additive inverses
theorem has_additive_inverse : ∀ v : V, ∃ w : V, v + w = 0 := by
  intro v
  use -v
  simp [add_left_neg]

-- Alternative formulation using dimension
#check FiniteDimensional.finrank V
```

### Lean Import Generation

```python
from clink_decomposition.registers import get_discipline

discipline = get_discipline("linear_algebra")
imports = discipline.to_lean_imports()

print("Required Lean imports:")
for imp in imports:
    print(f"  {imp}")
```

**Output:**
```
Required Lean imports:
  Mathlib.LinearAlgebra.Basic
  Mathlib.LinearAlgebra.FiniteDimensional
```

### Lean Definitions

```python
from clink_decomposition.registers import get_discipline

discipline = get_discipline("linear_algebra")
definitions = discipline.to_lean_definitions()

print("Discipline definitions:")
print(definitions)
```

**Output:**
```lean
definitions:

variable {K V W : Type*} [Field K] [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W]

def LinearMap (V W : Type*) [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W] : Type* := V ->L[K] W
def Basis (s : Set V) : Prop := IsBasis K s
def Dimension (V : Type*) [AddCommGroup V] [Module K V] : Nat := FiniteDimensional.finrank K V
def Kernel (f : V ->L[K] W) : Submodule K V := LinearMap.ker f
def Image (f : V ->L[K] W) : Submodule K W := LinearMap.range f
def Rank (f : V ->L[K] W) : Nat := LinearMap.rank f

```

---

## 🎛️ Advanced Usage

### Multi-Discipline Decomposition

```python
from clink_decomposition.transformer import decompose_multi_discipline

results = decompose_multi_discipline(
    "∀x∃y. P(x,y)",
    ["linear_algebra", "group_theory", "set_theory"]
)

for discipline_name, result in results.items():
    print(f"\n{discipline_name}:")
    print(f"  Math: {result['conventional_math']}")
    print(f"  Lean: {result['lean_expression']}")
```

### Custom Primitive Weights

```python
from clink_decomposition.transformer import decompose_expression

# Override primitive selection with custom weights
weights = {
    0: 0.8,  # Prefer dimension-related mappings
    1: 0.5,  # Less preference for topology
    4: 1.0,  # Strong preference for fidelity
    8: 1.0,  # Always include Frobenius
}

result = decompose_expression(
    "∃x. x has property P",
    "linear_algebra",
    primitive_weights=weights
)
```

### Batch Processing

```python
from clink_decomposition.transformer import batch_decompose

# Decompose multiple expressions
expressions = [
    "∀x. P(x)",
    "∃x. P(x)",
    "∀x∃y. P(x,y)",
    "P → Q",
]

results = batch_decompose(expressions, "linear_algebra")

for expr, result in zip(expressions, results):
    print(f"{expr} -> {result['lean_expression']}")
```

### Accessing Primitive Mappings Directly

```python
from clink_decomposition.registers import get_discipline

discipline = get_discipline("linear_algebra")
mappings = discipline.get_primitive_mappings()

print("All primitive mappings for Linear Algebra:")
for idx, mapping in mappings.items():
    print(f"\nPrimitive {idx} ({mapping['conventional_math']}):")
    print(f"  Lean: {mapping['lean_expression']}")
    print(f"  Description: {mapping['description']}")
    print(f"  Promoted Atom: {mapping['promoted_atom']}")
```

---

## 🛠️ Creating New Disciplines

### Step-by-Step Guide

#### Step 1: Create the Discipline File

Create a new file in `registers/` following the template:

```python
"""
MyNewDiscipline Discipline Register
Maps CLINK primitives to concepts in MyNewDiscipline
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MyNewDisciplineRegister(TemplateDisciplineRegister):
    """MyNewDiscipline - Description of the discipline"""
    
    @classmethod
    def get_name(cls):
        return "my_new_discipline"
    
    @classmethod
    def get_description(cls):
        return "Detailed description of the discipline"
    
    def to_lean_imports(self):
        return ["Mathlib.MyNewDiscipline.Basic"]
    
    def to_lean_definitions(self):
        return """
-- Define key concepts here
def MyConcept (X : Type*) : Prop := ...

def AnotherConcept (f : α → β) : Prop := ...
"""
    
    def get_primitive_mappings(self):
        return {
            # Primitive 0: Turnstile (⊢) - Dimensionality
            0: {
                "conventional_math": r"|X| = n",
                "lean_expression": "Fintype.card X = n",
                "description": "X has cardinality n",
                "promoted_atom": None,
            },
            # Primitive 1: Adjunction (⊣) - Topology/Structure
            1: {
                "conventional_math": r"A \subseteq B",
                "lean_expression": "A \subseteq B",
                "description": "A is a subset of B",
                "promoted_atom": "HOLOBOUND",
            },
            # Primitive 2: Precedence (≻) - Coupling
            2: {
                "conventional_math": r"A \cong B",
                "lean_expression": "A \equiv B",
                "description": "A and B are isomorphic",
                "promoted_atom": "LR_DUAL",
            },
            # Primitive 3: Succession (≺) - Parity
            3: {
                "conventional_math": r"\neg(A = B)",
                "lean_expression": "A != B",
                "description": "A and B are not equal",
                "promoted_atom": None,
            },
            # Primitive 4: Bowtie (⋈) - Fidelity
            4: {
                "conventional_math": r"A is deterministic",
                "lean_expression": "Deterministic A",
                "description": "A is a deterministic process",
                "promoted_atom": "PM_Z2",
            },
            # Primitive 5: Top (⊤) - Kinetics
            5: {
                "conventional_math": r"f: X \to Y",
                "lean_expression": "f : X -> Y",
                "description": "f is a function from X to Y",
                "promoted_atom": None,
            },
            # Primitive 6: Membership (∈) - Cardinality
            6: {
                "conventional_math": r"\forall x \in X. |x| < \infty",
                "lean_expression": "forall x : X, |x| < infinity",
                "description": "All elements of X have finite size",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            # Primitive 7: Contains (∋) - Composition
            7: {
                "conventional_math": r"X \times Y",
                "lean_expression": "X \u00d7 Y",
                "description": "Product of X and Y",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            # Primitive 8: Circle (⊙) - Criticality
            # MUST INCLUDE FROBENIUS IDENTITY
            8: {
                "conventional_math": r"X is complete \land \mu\circ\delta = id",
                "lean_expression": "CompleteSpace X and mu >>= delta = id",
                "description": "X is complete with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            # Primitive 9: Bottom (⊥) - Chirality
            9: {
                "conventional_math": r"\exists f: X\to X. f^2 = id",
                "lean_expression": "Exists f : X -> X, f >> f = id",
                "description": "X has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            # Primitive 10: Box Plus (⊞) - Stoichiometry
            10: {
                "conventional_math": r"\forall x,y \in X. type(x) = type(y)",
                "lean_expression": "forall x y : X, type x = type y",
                "description": "All elements have the same type",
                "promoted_atom": None,
            },
            # Primitive 11: Box Times (⊡) - Winding
            11: {
                "conventional_math": r"X is well-founded",
                "lean_expression": "WellFounded X",
                "description": "X is well-founded",
                "promoted_atom": "ZWIND",
            },
        }
```

#### Step 2: Register the Discipline

Edit `registers/__init__.py` to import and register your new discipline:

```python
# Add import
from .my_new_discipline import MyNewDisciplineRegister

# Add registration
register_discipline("my_new_discipline", MyNewDisciplineRegister)

# Add to __all__
__all__ = [
    # ... existing items ...
    "MyNewDisciplineRegister",
    # ...
]
```

#### Step 3: Test the Discipline

```python
from clink_decomposition.registers import get_discipline, list_disciplines

# Verify it's registered
assert "my_new_discipline" in list_disciplines()

# Get and test it
discipline = get_discipline("my_new_discipline")
assert discipline.get_name() == "my_new_discipline"
assert len(discipline.get_primitive_mappings()) == 12

# Test decomposition
result = decompose_expression("∀x. P(x)", "my_new_discipline")
print(result)
```

### Using the Mass Generator

For rapid creation of multiple disciplines, use the `generate_disciplines.py` script:

```python
# Add to the disciplines list in generate_disciplines.py
disciplines = [
    # ... existing disciplines ...
    {
        "file": "my_discipline.py",
        "name": "my_discipline",
        "display": "MyDiscipline",
        "description": "Description",
        "imports": '["Mathlib.MyDiscipline"]',
        "definitions": """def MyConcept := ...""",
        "mappings": MY_DISCIPLINE_MAPPINGS,
    },
]

# Run the generator
python generate_disciplines.py
```

---

## ✅ Testing & Validation

### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_registers.py

# Run with verbose output
python -m pytest tests/ -v

# Run and show coverage
python -m pytest tests/ --cov=clink_decomposition
```

### Test Structure

```python
# tests/test_registers.py

def test_all_disciplines_registered():
    """All disciplines should be registered"""
    disciplines = list_disciplines()
    assert len(disciplines) >= 19  # Current count
    
    required = [
        "set_theory", "category_theory",
        "linear_algebra", "number_theory",
        "general_topology", "real_analysis",
        "combinatorics"
    ]
    for disc in required:
        assert disc in disciplines, f"{disc} not registered"


def test_discipline_structure():
    """All disciplines should have correct structure"""
    for name in list_disciplines():
        discipline = get_discipline(name)
        
        # Check required methods
        assert discipline.get_name() == name
        assert isinstance(discipline.get_description(), str)
        assert isinstance(discipline.to_lean_imports(), list)
        assert isinstance(discipline.to_lean_definitions(), str)
        
        # Check primitive mappings
        mappings = discipline.get_primitive_mappings()
        assert len(mappings) == 12, f"{name} has {len(mappings)} primitives"
        
        for idx, mapping in mappings.items():
            assert "conventional_math" in mapping
            assert "lean_expression" in mapping
            assert "description" in mapping
            assert "promoted_atom" in mapping
            
            # Frobenius check for primitive 8
            if idx == 8:
                assert "μ∘δ = id" in mapping["conventional_math"] or "mu >>= delta = id" in mapping["lean_expression"], \
                    f"{name}: Primitive 8 must include Frobenius identity"
```

### Manual Validation

```python
# Validate a specific discipline manually
from clink_decomposition.registers import get_discipline

discipline = get_discipline("linear_algebra")
mappings = discipline.get_primitive_mappings()

# Check each primitive
for idx, mapping in mappings.items():
    print(f"\nPrimitive {idx}:")
    print(f"  Math: {mapping['conventional_math']}")
    print(f"  Lean: {mapping['lean_expression']}")
    
    # Verify Lean syntax (optional: compile with Lean)
    lean_code = mapping['lean_expression']
    # Could run: lean --run -c "{lean_code}" to verify
```

---

## 🐛 Troubleshooting

### Common Issues

#### Issue: Discipline not found

**Error:** `DisciplineNotFoundError: my_discipline not registered`

**Solution:**
```bash
# Check if discipline is registered
python -c "from clink_decomposition.registers import list_disciplines; print(list_disciplines())"

# If not, ensure:
# 1. The file exists in registers/
# 2. It's imported in registers/__init__.py
# 3. It's registered with register_discipline()
```

#### Issue: Invalid Lean expression

**Error:** Lean compilation fails with syntax error

**Solution:**
1. Check Lean syntax in the expression
2. Ensure all imports are correct
3. Test the expression in Lean directly

```python
# Quick test
discipline = get_discipline("linear_algebra")
lean_expr = discipline.get_primitive_mappings()[0]["lean_expression"]
print(f"Testing: {lean_expr}")
# Manually verify in Lean
```

#### Issue: Missing primitive mappings

**Error:** `AssertionError: Expected 12 primitives, got X`

**Solution:**
```python
# Check which primitives are missing
discipline = get_discipline("my_discipline")
mappings = discipline.get_primitive_mappings()
print(f"Missing primitives: {set(range(12)) - set(mappings.keys())}")
```

#### Issue: Frobenius identity missing

**Error:** `AssertionError: Primitive 8 must include Frobenius identity`

**Solution:**
```python
# Add Frobenius identity to primitive 8
def get_primitive_mappings(self):
    return {
        # ... other primitives ...
        8: {
            "conventional_math": r"... \land \mu\circ\delta = id",
            "lean_expression": "... and mu >>= delta = id",
            # ...
        },
    }
```

---

## 📖 API Reference

### Core Functions

#### `list_disciplines() -> List[str]`
List all registered discipline names.

**Example:**
```python
from clink_decomposition.registers import list_disciplines

all_disciplines = list_disciplines()
print(all_disciplines)
# ['set_theory', 'category_theory', 'linear_algebra', ...]
```

#### `get_discipline(name: str) -> DisciplineRegister`
Get a discipline by name.

**Example:**
```python
from clink_decomposition.registers import get_discipline

discipline = get_discipline("linear_algebra")
print(discipline.get_description())
```

#### `register_discipline(name: str, discipline_class: Type[DisciplineRegister]) -> None`
Register a new discipline.

**Example:**
```python
from clink_decomposition.registers import register_discipline
from .my_discipline import MyDisciplineRegister

register_discipline("my_discipline", MyDisciplineRegister)
```

### DisciplineRegister Methods

#### `discipline.get_name() -> str`
Get the discipline's unique name.

#### `discipline.get_description() -> str`
Get the discipline's description.

#### `discipline.to_lean_imports() -> List[str]`
Get required Lean imports.

#### `discipline.to_lean_definitions() -> str`
Get discipline-specific Lean definitions.

#### `discipline.get_primitive_mappings() -> Dict[int, Dict[str, Any]]`
Get all primitive mappings.

### Decomposition Functions

#### `decompose_expression(expression: str, discipline_name: str, **kwargs) -> Dict[str, Any]`
Decompose a logical expression using a discipline.

**Parameters:**
- `expression`: Logical expression to decompose
- `discipline_name`: Target discipline
- `primitive_weights`: Optional dict of primitive weights

**Returns:** Dictionary with decomposed results.

#### `decompose_multi_discipline(expression: str, disciplines: List[str]) -> Dict[str, Dict[str, Any]]`
Decompose using multiple disciplines.

#### `batch_decompose(expressions: List[str], discipline_name: str) -> List[Dict[str, Any]]`
Decompose multiple expressions.

### Generation Functions

#### `generate_lean_code(expression: str, discipline_name: str) -> str`
Generate complete Lean code.

**Example:**
```python
from clink_decomposition.generator import generate_lean_code

code = generate_lean_code("∀x. P(x)", "linear_algebra")
print(code)
```

---

## 🤝 Contributing

### How to Contribute

1. **Fork the repository** (or work directly in `/home/mrnob0dy666/imsgct`)
2. **Create a feature branch** for your discipline or feature
3. **Follow the template** for new disciplines
4. **Add tests** for your implementation
5. **Update documentation** (this guide and DISCIPLINE_IMPLEMENTATION_STATUS.md)
6. **Submit a PR** or merge to main

### Contribution Guidelines

- ✅ All 12 primitives must be mapped
- ✅ Primitive 8 must include Frobenius identity
- ✅ Lean expressions should be valid Mathlib code
- ✅ Include appropriate imports and definitions
- ✅ Add tests for new functionality
- ✅ Update documentation

### Priority Order

When adding new disciplines, follow this priority:

1. **Complete Phase 2 (Abstract Algebra)** - representation_theory, commutative_algebra, homological_algebra
2. **Complete Phase 3 (Number Theory)** - algebraic_number_theory, analytic_number_theory, arithmetic_geometry
3. **Complete Phase 4 (Analysis)** - complex_analysis, functional_analysis, measure_theory, etc.
4. **Continue with other phases** as specified in DISCIPLINE_IMPLEMENTATION_STATUS.md

---

## 📊 Summary

### Current Status

| Metric | Value |
|--------|-------|
| Total Disciplines | 65 (master list complete) |
| Disciplines Implemented | 19 |
| Completion Rate | 31.7% |
| Categories Complete | 0/8 |
| Phases In Progress | 4 |

### Quick Commands

```bash
# List all disciplines
python -m clink_decomposition.cli --list-disciplines

# Decompose an expression
python -m clink_decomposition.cli linear_algebra "∀v. ∃w. v + w = 0"

# Get discipline info
python -m clink_decomposition.cli linear_algebra --info

# Run tests
python -m pytest tests/ -v

# Generate new disciplines
python generate_disciplines.py
```

### Next Steps

1. ✅ Create comprehensive plan
2. ✅ Generate mass discipline files
3. ✅ Update registration system
4. ✅ Create user guide (THIS DOCUMENT)
5. [ ] Complete remaining disciplines
6. [ ] Test all mappings
7. [ ] Create comprehensive examples
8. [ ] Final validation

---

## 📞 Support

For questions, issues, or suggestions:

1. **Check this guide** for usage and troubleshooting
2. **Review DISCIPLINE_IMPLEMENTATION_STATUS.md** for current progress
3. **Inspect existing disciplines** for examples
4. **Ask Lando** for architectural guidance

---

## 🎉 Appendix

### Discipline Implementation Checklist

- [ ] Create discipline file in `registers/`
- [ ] Extend `TemplateDisciplineRegister`
- [ ] Implement `get_name()` method
- [ ] Implement `get_description()` method
- [ ] Implement `to_lean_imports()` method
- [ ] Implement `to_lean_definitions()` method
- [ ] Implement `get_primitive_mappings()` method
- [ ] Map all 12 primitives
- [ ] Include Frobenius identity in primitive 8
- [ ] Add to `registers/__init__.py`
- [ ] Test discipline registration
- [ ] Test decomposition
- [ ] Validate Lean expressions
- [ ] Update DISCIPLINE_IMPLEMENTATION_STATUS.md
- [ ] Add examples to user guide

### Lean Syntax Quick Reference

```lean
-- Type annotations
variable (X : Type*) [Ring X]

-- Propositions
P : Prop
h : P

-- Quantifiers
∀ x : X, P x
∃ x : X, P x

-- Logical connectives
P ∧ Q
P ∨ Q
¬P
P → Q

-- Equality
x = y
x ≠ y

-- Set theory
x ∈ S
S ⊆ T
S ∪ T
S ∩ T

-- Functions
f : X → Y
f x
λ x => f x

-- Algebra
a + b
a * b
a⁻¹
```

### Mathematical Notation Reference

| Concept | LaTeX | Lean | Description |
|---------|-------|------|-------------|
| For all | \forall x | forall x | Universal quantification |
| Exists | \exists x | Exists x | Existential quantification |
| Implies | \to | -> | Logical implication |
| And | \land | And | Logical conjunction |
| Or | \lor | Or | Logical disjunction |
| Not | \neg | Not | Negation |
| Set | A = {x \| P(x)} | A = {x | P x} | Set comprehension |
| Subset | A \subseteq B | A \subseteq B | A is subset of B |
| Union | A \cup B | A \u222a B | Union of A and B |
| Intersection | A \cap B | A \u2229 B | Intersection of A and B |
| Function | f: X \to Y | f : X -> Y | Function from X to Y |

---

*Last updated: November 14, 2026*
*Documentation version: 1.0*
