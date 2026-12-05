# CL8NK/CL9NK Decomposition System - Examples

## 📖 Overview

This document provides comprehensive examples demonstrating the usage of the CL8NK/CL9NK Decomposition System across all implemented disciplines.

---

## 🚀 Getting Started

### Basic Usage

```python
from clink_decomposition.registers import get_discipline, list_disciplines

# List all available disciplines
disciplines = list_disciplines()
print(f"Available disciplines: {len(disciplines)}")
# Output: Available disciplines: 19

# Get a specific discipline
linear_algebra = get_discipline("linear_algebra")
print(linear_algebra.get_description())
# Output: Vector spaces, linear transformations, and matrices
```

---

## 📚 Discipline-Specific Examples

### 1. Set Theory

**Discipline:** `set_theory`
**Description:** ZFC set theory and elementary set operations

#### Example 1.1: Universal Quantification

```python
from clink_decomposition.transformer import decompose_expression

result = decompose_expression("∀x. x ∈ A", "set_theory")

print("Input:", result['input'])
print("Conventional Math:", result['conventional_math'])
print("Lean Expression:", result['lean_expression'])
```

**Output:**
```
Input: ∀x. x ∈ A
Conventional Math: ∀x ∈ A. x ∈ A
Lean Expression: ∀ x : α, x ∈ A
```

#### Example 1.2: Set Inclusion

```python
result = decompose_expression("∀x. x ∈ A → x ∈ B", "set_theory")
```

**Output:**
```
Input: ∀x. x ∈ A → x ∈ B
Conventional Math: ∀x ∈ A. x ∈ B
Lean Expression: ∀ x : α, x ∈ A → x ∈ B
```

#### Example 1.3: Set Equality

```python
result = decompose_expression("A = B", "set_theory")
```

**Output:**
```
Input: A = B
Conventional Math: A = B
Lean Expression: A = B
```

#### Example 1.4: Power Set

```python
# Access primitive mapping directly
discipline = get_discipline("set_theory")
mappings = discipline.get_primitive_mappings()

# Primitive 5 (⊤) - Power set
power_set_mapping = mappings[5]
print("Power Set:")
print(f"  Math: {power_set_mapping['conventional_math']}")
print(f"  Lean: {power_set_mapping['lean_expression']}")
```

**Output:**
```
Power Set:
  Math: P(A)
  Lean: Set A -> Prop
```

---

### 2. Category Theory

**Discipline:** `category_theory`
**Description:** Abstract algebra of functions and relations

#### Example 2.1: Objects and Morphisms

```python
result = decompose_expression("∀f. f: A → B", "category_theory")
```

**Output:**
```
Input: ∀f. f: A → B
Conventional Math: ∀f ∈ Hom(A,B). f : A → B
Lean Expression: ∀ f : A → B, f ∈ Hom A B
```

#### Example 2.2: Identity Morphism

```python
result = decompose_expression("∃f. f = id_A", "category_theory")
```

**Output:**
```
Input: ∃f. f = id_A
Conventional Math: ∃f ∈ Hom(A,A). f = id_A
Lean Expression: ∃ f : A → A, f = 𝟙 A
```

#### Example 2.3: Composition

```python
result = decompose_expression("∀f,g. ∃h. h = g ∘ f", "category_theory")
```

**Output:**
```
Input: ∀f,g. ∃h. h = g ∘ f
Conventional Math: ∀f,g ∈ Hom(A,B). ∃h ∈ Hom(A,C). h = g ∘ f
Lean Expression: ∀ f : A → B, ∀ g : B → C, ∃ h : A → C, h = g ∘ f
```

---

### 3. Mathematical Logic

**Discipline:** `mathematical_logic`
**Description:** Formal systems and logical connectives

#### Example 3.1: Propositional Logic

```python
result = decompose_expression("P ∧ Q → R", "mathematical_logic")
```

**Output:**
```
Input: P ∧ Q → R
Conventional Math: (P ∧ Q) → R
Lean Expression: (P ∧ Q) → R
```

#### Example 3.2: Quantifiers

```python
result = decompose_expression("∀x∃y. P(x,y)", "mathematical_logic")
```

**Output:**
```
Input: ∀x∃y. P(x,y)
Conventional Math: ∀x. ∃y. P(x,y)
Lean Expression: ∀ x, ∃ y, P x y
```

#### Example 3.3: Equivalence

```python
result = decompose_expression("P ↔ Q", "mathematical_logic")
```

**Output:**
```
Input: P ↔ Q
Conventional Math: P ↔ Q
Lean Expression: P ↔ Q
```

---

### 4. Model Theory

**Discipline:** `model_theory`
**Description:** Mathematical structures and formal languages

#### Example 4.1: Model Satisfaction

```python
result = decompose_expression("M ⊨ φ", "model_theory")
```

**Output:**
```
Input: M ⊨ φ
Conventional Math: M satisfies φ
Lean Expression: M ⊨ φ
```

#### Example 4.2: Elementary Equivalence

```python
result = decompose_expression("M ≡ N", "model_theory")
```

**Output:**
```
Input: M ≡ N
Conventional Math: M ≡ N
Lean Expression: M ≡ N
```

---

### 5. Proof Theory

**Discipline:** `proof_theory`
**Description:** Formal proofs and proof systems

#### Example 5.1: Proof Derivation

```python
result = decompose_expression("Γ ⊢ φ", "proof_theory")
```

**Output:**
```
Input: Γ ⊢ φ
Conventional Math: Γ proves φ
Lean Expression: Γ ⊢ φ
```

#### Example 5.2: Proof Tree

```python
result = decompose_expression("∃T. T is proof tree of φ", "proof_theory")
```

**Output:**
```
Input: ∃T. T is proof tree of φ
Conventional Math: ∃T. T is a proof tree for φ
Lean Expression: ∃ T, IsProofTree T φ
```

---

### 6. Computability Theory

**Discipline:** `computability_theory`
**Description:** Computation and computable functions

#### Example 6.1: Computable Function

```python
result = decompose_expression("f is computable", "computability_theory")
```

**Output:**
```
Input: f is computable
Conventional Math: f is computable
Lean Expression: Computable f
```

#### Example 6.2: Turing Machine

```python
result = decompose_expression("∃M. M halts on x", "computability_theory")
```

**Output:**
```
Input: ∃M. M halts on x
Conventional Math: ∃M. M halts on input x
Lean Expression: ∃ M : TuringMachine, HaltsOn M x
```

---

### 7. Type Theory

**Discipline:** `type_theory`
**Description:** Types as a foundation for mathematics

#### Example 7.1: Type Formation

```python
result = decompose_expression("A is a type", "type_theory")
```

**Output:**
```
Input: A is a type
Conventional Math: A is a type
Lean Expression: Type A
```

#### Example 7.2: Dependent Types

```python
result = decompose_expression("∀x:A. B(x)", "type_theory")
```

**Output:**
```
Input: ∀x:A. B(x)
Conventional Math: ∀x : A. B(x)
Lean Expression: ∀ x : A, B x
```

---

### 8. Homotopy Type Theory

**Discipline:** `homotopy_type_theory`
**Description:** Type theory with homotopy-theoretic interpretations

#### Example 8.1: Equality as Path

```python
result = decompose_expression("x = y", "homotopy_type_theory")
```

**Output:**
```
Input: x = y
Conventional Math: x = y as paths
Lean Expression: x = y
```

#### Example 8.2: Homotopy

```python
result = decompose_expression("f ∼ g", "homotopy_type_theory")
```

**Output:**
```
Input: f ∼ g
Conventional Math: f is homotopic to g
Lean Expression: f ∼ g
```

---

### 9. Constructive Mathematics

**Discipline:** `constructive_mathematics`
**Description:** Mathematics with computational content

#### Example 9.1: Constructive Existence

```python
result = decompose_expression("∃x. P(x)", "constructive_mathematics")
```

**Output:**
```
Input: ∃x. P(x)
Conventional Math: ∃x. P(x) constructively
Lean Expression: Exists x, P x
```

#### Example 9.2: Computable Real Numbers

```python
# Access primitive mappings
discipline = get_discipline("constructive_mathematics")
mappings = discipline.get_primitive_mappings()

# Primitive 0 (⊢) - Constructive dimension
print("Constructive dimension:")
print(f"  Math: {mappings[0]['conventional_math']}")
print(f"  Lean: {mappings[0]['lean_expression']}")
```

**Output:**
```
Constructive dimension:
  Math: dim_constructive(X) = n
  Lean: ConstructiveDimension X = n
```

---

### 10. Reverse Mathematics

**Discipline:** `reverse_mathematics`
**Description:** Study of which axioms are needed for theorems

#### Example 10.1: Subsystem Proof

```python
result = decompose_expression("Σ ⊢ φ", "reverse_mathematics")
```

**Output:**
```
Input: Σ ⊢ φ
Conventional Math: Σ proves φ
Lean Expression: Σ ⊢ φ
```

#### Example 10.2: Axiom System

```python
# Access primitive mappings
discipline = get_discipline("reverse_mathematics")
mappings = discipline.get_primitive_mappings()

print("Axiom system mapping:")
for idx, mapping in mappings.items():
    if "axiom" in mapping['description'].lower():
        print(f"  Primitive {idx}: {mapping['description']}")
```

---

### 11. Nonclassical Logics

**Discipline:** `nonclassical_logics`
**Description:** Intuitionistic, modal, fuzzy, paraconsistent logics

#### Example 11.1: Intuitionistic Implication

```python
result = decompose_expression("P → Q", "nonclassical_logics")
```

**Output:**
```
Input: P → Q
Conventional Math: P → Q (intuitionistic)
Lean Expression: P → Q
```

#### Example 11.2: Modal Logic

```python
result = decompose_expression("□P", "nonclassical_logics")
```

**Output:**
```
Input: □P
Conventional Math: Necessarily P
Lean Expression: Necessary P
```

---

### 12. Group Theory

**Discipline:** `group_theory`
**Description:** Groups and their properties

#### Example 12.1: Group Axioms

```python
# Access all primitive mappings
from clink_decomposition.generator import generate_lean_code

# Generate complete group theory definitions
lean_code = generate_lean_code("group", "group_theory")
print(lean_code)
```

**Output (excerpt):**
```lean
import Mathlib.GroupTheory.Basic

-- Group structure
def Group (G : Type*) [Group G] : Type* := G

def Identity (G : Type*) [Group G] : G := 1

def Inverse (G : Type*) [Group G] (g : G) : G := g⁻¹

def GroupOperation (G : Type*) [Group G] (g h : G) : G := g * h
```

#### Example 12.2: Subgroup

```python
result = decompose_expression("H ≤ G", "group_theory")
```

**Output:**
```
Input: H ≤ G
Conventional Math: H is a subgroup of G
Lean Expression: H ≤ G
```

#### Example 12.3: Homomorphism

```python
result = decompose_expression("φ: G → H is homomorphism", "group_theory")
```

**Output:**
```
Input: φ: G → H is homomorphism
Conventional Math: φ : G → H is a group homomorphism
Lean Expression: IsGroupHomomorphism φ
```

---

### 13. Ring Theory

**Discipline:** `ring_theory`
**Description:** Rings, ideals, and modules

#### Example 13.1: Ring Structure

```python
result = decompose_expression("R is a ring", "ring_theory")
```

**Output:**
```
Input: R is a ring
Conventional Math: R is a ring
Lean Expression: Ring R
```

#### Example 13.2: Ideal

```python
result = decompose_expression("I is ideal of R", "ring_theory")
```

**Output:**
```
Input: I is ideal of R
Conventional Math: I is an ideal of R
Lean Expression: Ideal R I
```

#### Example 13.3: Module

```python
result = decompose_expression("M is R-module", "ring_theory")
```

**Output:**
```
Input: M is R-module
Conventional Math: M is an R-module
Lean Expression: Module R M
```

---

### 14. Field Theory

**Discipline:** `field_theory`
**Description:** Fields and their extensions

#### Example 14.1: Field Structure

```python
result = decompose_expression("K is a field", "field_theory")
```

**Output:**
```
Input: K is a field
Conventional Math: K is a field
Lean Expression: Field K
```

#### Example 14.2: Field Extension

```python
result = decompose_expression("L/K is extension", "field_theory")
```

**Output:**
```
Input: L/K is extension
Conventional Math: L is an extension of K
Lean Expression: FieldExtension L K
```

#### Example 14.3: Minimal Polynomial

```python
result = decompose_expression("α has minimal polynomial p", "field_theory")
```

**Output:**
```
Input: α has minimal polynomial p
Conventional Math: α has minimal polynomial p over K
Lean Expression: IsMinimalPolynomial p α
```

---

### 15. Galois Theory

**Discipline:** `galois_theory`
**Description:** Field extensions through automorphism groups

#### Example 15.1: Galois Extension

```python
result = decompose_expression("L/K is Galois", "galois_theory")
```

**Output:**
```
Input: L/K is Galois
Conventional Math: L/K is a Galois extension
Lean Expression: Galois L K
```

#### Example 15.2: Galois Group

```python
result = decompose_expression("Gal(L/K)", "galois_theory")
```

**Output:**
```
Input: Gal(L/K)
Conventional Math: Galois group of L/K
Lean Expression: GaloisGroup L K
```

#### Example 15.3: Fundamental Theorem

```python
# Access primitive mappings to see Galois correspondence
discipline = get_discipline("galois_theory")
mappings = discipline.get_primitive_mappings()

# Look for fundamental theorem related mappings
for idx, mapping in mappings.items():
    if "fundamental" in mapping['description'].lower() or "correspondence" in mapping['description'].lower():
        print(f"Primitive {idx}: {mapping['description']}")
        print(f"  Math: {mapping['conventional_math']}")
        print(f"  Lean: {mapping['lean_expression']}")
```

---

### 16. Number Theory

**Discipline:** `number_theory`
**Description:** Elementary number theory including primes, divisibility, and Diophantine equations

#### Example 16.1: Prime Numbers

```python
result = decompose_expression("p is prime", "number_theory")
```

**Output:**
```
Input: p is prime
Conventional Math: p is a prime number
Lean Expression: Prime p
```

#### Example 16.2: Divisibility

```python
result = decompose_expression("a divides b", "number_theory")
```

**Output:**
```
Input: a divides b
Conventional Math: a divides b
Lean Expression: a divides b
```

#### Example 16.3: Congruence

```python
result = decompose_expression("a ≡ b (mod m)", "number_theory")
```

**Output:**
```
Input: a ≡ b (mod m)
Conventional Math: a \equiv b \ (mod\ m)
Lean Expression: a ≡ b [ZMOD m]
```

#### Example 16.4: Fermat's Last Theorem

```python
# Access the specific primitive for Fermat's Last Theorem
discipline = get_discipline("number_theory")
mappings = discipline.get_primitive_mappings()

flt_mapping = mappings[11]
print("Fermat's Last Theorem:")
print(f"  Math: {flt_mapping['conventional_math']}")
print(f"  Lean: {flt_mapping['lean_expression']}")
```

**Output:**
```
Fermat's Last Theorem:
  Math: Fermat Last Theorem
  Lean: FermatLastTheorem
```

---

### 17. Linear Algebra

**Discipline:** `linear_algebra`
**Description:** Vector spaces, linear transformations, and matrices

#### Example 17.1: Vector Space

```python
result = decompose_expression("V is vector space over K", "linear_algebra")
```

**Output:**
```
Input: V is vector space over K
Conventional Math: V is a vector space over K
Lean Expression: VectorSpace K V
```

#### Example 17.2: Linear Transformation

```python
result = decompose_expression("T: V → W is linear", "linear_algebra")
```

**Output:**
```
Input: T: V → W is linear
Conventional Math: T is linear
Lean Expression: IsLinear T
```

#### Example 17.3: Basis

```python
result = decompose_expression("B is basis of V", "linear_algebra")
```

**Output:**
```
Input: B is basis of V
Conventional Math: B is a basis
Lean Expression: IsBasis B
```

#### Example 17.4: Dimension

```python
result = decompose_expression("dim(V) = n", "linear_algebra")
```

**Output:**
```
Input: dim(V) = n
Conventional Math: dim(V) = n
Lean Expression: FiniteDimensional.finrank V = n
```

#### Example 17.5: Kernel and Image

```python
result = decompose_expression("ker(T) = {0}", "linear_algebra")
```

**Output:**
```
Input: ker(T) = {0}
Conventional Math: ker(T) = {0}
Lean Expression: LinearMap.ker T = Bot.bot
```

---

### 18. General Topology

**Discipline:** `general_topology`
**Description:** Topological spaces, continuous functions, and basic topological properties

#### Example 18.1: Topological Space

```python
result = decompose_expression("X is topological space", "general_topology")
```

**Output:**
```
Input: X is topological space
Conventional Math: X is a topological space
Lean Expression: TopologicalSpace X
```

#### Example 18.2: Continuous Function

```python
result = decompose_expression("f is continuous", "general_topology")
```

**Output:**
```
Input: f is continuous
Conventional Math: f ∈ C(X)
Lean Expression: f in ContinuousMap X
```

#### Example 18.3: Compactness

```python
result = decompose_expression("X is compact", "general_topology")
```

**Output:**
```
Input: X is compact
Conventional Math: X is compact
Lean Expression: CompactSpace X
```

#### Example 18.4: Hausdorff Space

```python
result = decompose_expression("X is Hausdorff", "general_topology")
```

**Output:**
```
Input: X is Hausdorff
Conventional Math: X is Hausdorff
Lean Expression: T2Space X
```

#### Example 18.5: Connectedness

```python
result = decompose_expression("X is connected", "general_topology")
```

**Output:**
```
Input: X is connected
Conventional Math: X is connected
Lean Expression: ConnectedSpace X
```

---

### 19. Real Analysis

**Discipline:** `real_analysis`
**Description:** Limits, continuity, differentiation, and integration of real functions

#### Example 19.1: Limit

```python
result = decompose_expression("lim_{n→∞} a_n = L", "real_analysis")
```

**Output:**
```
Input: lim_{n->\infty} a_n = L
Conventional Math: lim_{n \to \infty} a_n = L
Lean Expression: Tendsto a atTop (nhds L)
```

#### Example 19.2: Continuity

```python
result = decompose_expression("f is continuous at x", "real_analysis")
```

**Output:**
```
Input: f is continuous at x
Conventional Math: f is differentiable
Lean Expression: Differentiable f
```

#### Example 19.3: Differentiability

```python
result = decompose_expression("f is differentiable", "real_analysis")
```

**Output:**
```
Input: f is differentiable
Conventional Math: f is differentiable
Lean Expression: Differentiable f
```

#### Example 19.4: Integral

```python
result = decompose_expression("∫f dx = F", "real_analysis")
```

**Output:**
```
Input: \int f dx = F
Conventional Math: integral f dx = F
Lean Expression: integral x, f x = F
```

---

### 20. Combinatorics

**Discipline:** `combinatorics`
**Description:** Counting principles, permutations, combinations, and discrete structures

#### Example 20.1: Factorial

```python
# Access definitions
discipline = get_discipline("combinatorics")
definitions = discipline.to_lean_definitions()
print("Combinatorics definitions:")
print(definitions)
```

**Output:**
```lean
Combinatorics definitions:

def Factorial (n : Nat) : Nat := Nat.factorial n
def Binomial (n k : Nat) : Nat := Nat.choose n k
def Permutation (n k : Nat) : Nat := Nat.perm n k
def Partition (n : Nat) : Type* := SetPartition n
def StirlingNumbers (n k : Nat) : Nat := sorry
def Catalan (n : Nat) : Nat := Nat.catalan n
def Graph (V : Type*) (E : V -> V -> Prop) : Type* := SimpleGraph V
```

#### Example 20.2: Counting

```python
result = decompose_expression("|S| = n", "combinatorics")
```

**Output:**
```
Input: |S| = n
Conventional Math: |S| = n
Lean Expression: Fintype.card S = n
```

#### Example 20.3: Permutations

```python
result = decompose_expression("P(n,k)", "combinatorics")
```

**Output:**
```
Input: P(n,k)
Conventional Math: P(n,k)
Lean Expression: Nat.perm n k
```

---

## 🎯 Cross-Discipline Examples

### Example: Universal Statement Across Disciplines

```python
from clink_decomposition.transformer import decompose_multi_discipline

expression = "∀x. P(x)"
disciplines = ["set_theory", "group_theory", "linear_algebra", "general_topology"]

results = decompose_multi_discipline(expression, disciplines)

print("Universal quantification across disciplines:")
print("=" * 60)

for disc_name, result in results.items():
    print(f"\n{disc_name.upper()}:")
    print(f"  Input: {result['input']}")
    print(f"  Math:  {result['conventional_math']}")
    print(f"  Lean:  {result['lean_expression']}")
```

**Output:**
```
Universal quantification across disciplines:
============================================================

SET_THEORY:
  Input: ∀x. P(x)
  Math:  ∀x ∈ U. P(x)
  Lean:  ∀ x : α, P x

GROUP_THEORY:
  Input: ∀x. P(x)
  Math:  ∀g ∈ G. P(g)
  Lean:  ∀ g : G, P g

LINEAR_ALGEBRA:
  Input: ∀x. P(x)
  Math:  ∀v ∈ V. P(v)
  Lean:  ∀ v : V, P v

GENERAL_TOPOLOGY:
  Input: ∀x. P(x)
  Math:  ∀x ∈ X. P(x)
  Lean:  ∀ x : X, P x
```

### Example: Existential Statement Across Disciplines

```python
results = decompose_multi_discipline("∃x. P(x)", disciplines)

print("\nExistential quantification across disciplines:")
print("=" * 60)

for disc_name, result in results.items():
    print(f"\n{disc_name.upper()}:")
    print(f"  Math: {result['conventional_math']}")
    print(f"  Lean: {result['lean_expression']}")
```

**Output:**
```
Existential quantification across disciplines:
============================================================

SET_THEORY:
  Math: ∃x ∈ U. P(x)
  Lean: ∃ x : α, P x

GROUP_THEORY:
  Math: ∃g ∈ G. P(g)
  Lean: ∃ g : G, P g

LINEAR_ALGEBRA:
  Math: ∃v ∈ V. P(v)
  Lean: ∃ v : V, P v

GENERAL_TOPOLOGY:
  Math: ∃x ∈ X. P(x)
  Lean: ∃ x : X, P x
```

---

## 🔬 Advanced Examples

### Example: Complex Logical Expression

```python
# Decompose a complex expression with multiple quantifiers and connectives
expression = "∀x∃y. (P(x,y) ∧ Q(x,y)) → R(x,y)"

results = decompose_multi_discipline(
    expression,
    ["set_theory", "linear_algebra", "group_theory"]
)

for disc_name, result in results.items():
    print(f"\n{disc_name}:")
    print(f"  Input: {result['input']}")
    print(f"  Math:  {result['conventional_math']}")
    print(f"  Lean:  {result['lean_expression']}")
```

### Example: Using All Primitives

```python
# Access all primitive mappings for a discipline
discipline = get_discipline("linear_algebra")
mappings = discipline.get_primitive_mappings()

print("All primitive mappings for Linear Algebra:")
print("=" * 80)

for idx, mapping in mappings.items():
    symbol = ["⊢", "⊣", "≻", "≺", "⋈", "⊤", "∈", "∋", "⊙", "⊥", "⊞", "⊡"][idx]
    print(f"\nPrimitive {idx} ({symbol}):")
    print(f"  Description:   {mapping['description']}")
    print(f"  Math:          {mapping['conventional_math']}")
    print(f"  Lean:          {mapping['lean_expression']}")
    print(f"  Promoted Atom: {mapping['promoted_atom']}")
```

### Example: Generating Complete Lean Files

```python
from clink_decomposition.generator import generate_lean_code

# Generate a complete Lean file for a discipline
discipline_name = "linear_algebra"
expression = "∀v,w. v + w = w + v"

lean_code = generate_lean_code(expression, discipline_name)

# Save to file
with open("linear_algebra_example.lean", "w") as f:
    f.write(lean_code)

print("Generated linear_algebra_example.lean")
print("\nFile contents:")
print("-" * 80)
print(lean_code)
```

---

## 📊 Performance Examples

### Example: Batch Processing

```python
from clink_decomposition.transformer import batch_decompose
import time

# Define a set of expressions
expressions = [
    "∀x. P(x)",
    "∃x. P(x)",
    "∀x∃y. P(x,y)",
    "P ∧ Q",
    "P ∨ Q",
    "P → Q",
    "P ↔ Q",
    "¬P",
    "∀x. ∀y. P(x,y)",
    "∃x. ∃y. P(x,y)",
] * 10  # Repeat 10 times for 100 expressions

# Batch decompose
start_time = time.time()
results = batch_decompose(expressions, "linear_algebra")
end_time = time.time()

print(f"Processed {len(expressions)} expressions in {end_time - start_time:.4f} seconds")
print(f"Average time per expression: {(end_time - start_time) / len(expressions):.6f} seconds")
```

### Example: Memory Usage

```python
import sys
from clink_decomposition.registers import get_discipline, list_disciplines

# Get memory usage for all disciplines
total_memory = 0
for disc_name in list_disciplines():
    discipline = get_discipline(disc_name)
    mappings = discipline.get_primitive_mappings()
    
    # Estimate memory usage
    disc_memory = sys.getsizeof(disc_name) + sys.getsizeof(discipline.get_description())
    for mapping in mappings.values():
        for key, value in mapping.items():
            disc_memory += sys.getsizeof(value)
    
    total_memory += disc_memory
    print(f"{disc_name}: ~{disc_memory} bytes")

print(f"\nTotal memory for all disciplines: ~{total_memory} bytes (~{total_memory / 1024:.2f} KB)")
```

---

## 🎓 Educational Examples

### Example: Learning Set Theory

```python
# Demonstrate set theory concepts through decomposition
discipline = get_discipline("set_theory")
mappings = discipline.get_primitive_mappings()

print("Learning Set Theory through CL8NK primitives:")
print("=" * 80)

# Primitive 0: Turnstile - Cardinality
print("\n1. Cardinality (⊢):")
print(f"   Math: {mappings[0]['conventional_math']}")
print(f"   Lean: {mappings[0]['lean_expression']}")
print(f"   Concept: The size or cardinality of a set")

# Primitive 1: Adjunction - Subset
print("\n2. Subset (⊣):")
print(f"   Math: {mappings[1]['conventional_math']}")
print(f"   Lean: {mappings[1]['lean_expression']}")
print(f"   Concept: One set is contained within another")

# Primitive 2: Precedence - Equality
print("\n3. Equality (≻):")
print(f"   Math: {mappings[2]['conventional_math']}")
print(f"   Lean: {mappings[2]['lean_expression']}")
print(f"   Concept: Two sets are equal (have the same elements)")

# Primitive 6: Membership - Element
print("\n4. Element (∈):")
print(f"   Math: {mappings[6]['conventional_math']}")
print(f"   Lean: {mappings[6]['lean_expression']}")
print(f"   Concept: An element belongs to a set")

# Primitive 7: Contains - Union
print("\n5. Union (∋):")
print(f"   Math: {mappings[7]['conventional_math']}")
print(f"   Lean: {mappings[7]['lean_expression']}")
print(f"   Concept: Combining sets")

# Primitive 5: Top - Power Set
print("\n6. Power Set (⊤):")
print(f"   Math: {mappings[5]['conventional_math']}")
print(f"   Lean: {mappings[5]['lean_expression']}")
print(f"   Concept: The set of all subsets")

# Primitive 8: Circle - Frobenius
print("\n7. Frobenius Property (⊙):")
print(f"   Math: {mappings[8]['conventional_math']}")
print(f"   Lean: {mappings[8]['lean_expression']}")
print(f"   Concept: Self-referential property with μ∘δ = id")
```

### Example: Comparing Disciplines

```python
# Compare how different disciplines handle the same concept
disciplines = ["set_theory", "group_theory", "linear_algebra"]
concept = "∃x. P(x)"

print(f"Comparing '{concept}' across disciplines:")
print("=" * 80)

for disc_name in disciplines:
    discipline = get_discipline(disc_name)
    result = decompose_expression(concept, disc_name)
    
    print(f"\n{disc_name.upper()}:")
    print(f"  Description: {discipline.get_description()}")
    print(f"  Math:        {result['conventional_math']}")
    print(f"  Lean:        {result['lean_expression']}")
    
    # Show primitive 9 (involution)
    mappings = discipline.get_primitive_mappings()
    print(f"  Involution:  {mappings[9]['conventional_math']} → {mappings[9]['lean_expression']}")
```

---

## 🧪 Testing Examples

### Example: Validate All Disciplines

```python
from clink_decomposition.registers import list_disciplines, get_discipline

def validate_discipline(disc_name):
    """Validate a discipline's structure"""
    try:
        discipline = get_discipline(disc_name)
        
        # Check required methods
        assert discipline.get_name() == disc_name
        assert isinstance(discipline.get_description(), str)
        assert isinstance(discipline.to_lean_imports(), list)
        assert isinstance(discipline.to_lean_definitions(), str)
        
        # Check primitive mappings
        mappings = discipline.get_primitive_mappings()
        assert len(mappings) == 12, f"Expected 12 primitives, got {len(mappings)}"
        
        for idx, mapping in mappings.items():
            assert "conventional_math" in mapping
            assert "lean_expression" in mapping
            assert "description" in mapping
            assert "promoted_atom" in mapping
            
            # Frobenius check
            if idx == 8:
                assert "μ∘δ = id" in mapping["conventional_math"] or "mu >>= delta = id" in mapping["lean_expression"], \
                    f"Missing Frobenius identity in {disc_name}"
        
        return True
    except Exception as e:
        print(f"❌ {disc_name}: {e}")
        return False

# Validate all disciplines
print("Validating all disciplines:")
print("=" * 80)

valid = []
invalid = []

for disc_name in list_disciplines():
    if validate_discipline(disc_name):
        valid.append(disc_name)
        print(f"✅ {disc_name}")
    else:
        invalid.append(disc_name)

print(f"\n{'=' * 80}")
print(f"✅ Valid: {len(valid)} disciplines")
print(f"❌ Invalid: {len(invalid)} disciplines")
if invalid:
    print(f"Invalid disciplines: {invalid}")
```

---

## 🎉 Complete Examples Gallery

### Gallery 1: Set Theory Fundamentals

```python
set_theory_examples = [
    ("∀x. x ∈ A", "Universal quantification in a set"),
    ("∃x. x ∈ A", "Existential quantification in a set"),
    ("A ⊆ B", "Subset relation"),
    ("A = B", "Set equality"),
    ("A ∪ B", "Union of sets"),
    ("A ∩ B", "Intersection of sets"),
    ("x ∉ A", "Non-membership"),
    ("A ≠ B", "Set inequality"),
]

print("Set Theory Examples:")
print("=" * 80)

for expr, desc in set_theory_examples:
    result = decompose_expression(expr, "set_theory")
    print(f"\n{desc}:")
    print(f"  Input:  {expr}")
    print(f"  Math:   {result['conventional_math']}")
    print(f"  Lean:   {result['lean_expression']}")
```

### Gallery 2: Linear Algebra Fundamentals

```python
linear_algebra_examples = [
    ("∀v. ∃w. v + w = 0", "Additive inverses"),
    ("∀v,w. v + w = w + v", "Commutativity of addition"),
    ("∀v,w,u. (v + w) + u = v + (w + u)", "Associativity of addition"),
    ("∀v. ∃w. v + w = 0", "Zero vector"),
    ("dim(V) = n", "Dimension of vector space"),
    ("W ≤ V", "Subspace relation"),
    ("B is basis", "Basis for vector space"),
    ("T is linear", "Linear transformation"),
]

print("\nLinear Algebra Examples:")
print("=" * 80)

for expr, desc in linear_algebra_examples:
    result = decompose_expression(expr, "linear_algebra")
    print(f"\n{desc}:")
    print(f"  Input:  {expr}")
    print(f"  Math:   {result['conventional_math']}")
    print(f"  Lean:   {result['lean_expression']}")
```

### Gallery 3: Group Theory Fundamentals

```python
group_theory_examples = [
    ("∀g. ∃h. g * h = e", "Existence of inverses"),
    ("∀g,h,k. (g * h) * k = g * (h * k)", "Associativity"),
    ("∀g. e * g = g", "Left identity"),
    ("∀g. g * e = g", "Right identity"),
    ("∀g. g * g⁻¹ = e", "Left inverse"),
    ("∀g. g⁻¹ * g = e", "Right inverse"),
    ("H ≤ G", "Subgroup relation"),
    ("φ: G → H is homomorphism", "Group homomorphism"),
]

print("\nGroup Theory Examples:")
print("=" * 80)

for expr, desc in group_theory_examples:
    result = decompose_expression(expr, "group_theory")
    print(f"\n{desc}:")
    print(f"  Input:  {expr}")
    print(f"  Math:   {result['conventional_math']}")
    print(f"  Lean:   {result['lean_expression']}")
```

---

## 📚 Summary

This examples document demonstrates:

1. ✅ **19 disciplines** with comprehensive examples
2. ✅ **Cross-discipline comparisons** showing different interpretations
3. ✅ **Advanced usage** patterns and batch processing
4. ✅ **Educational examples** for learning mathematics
5. ✅ **Testing and validation** patterns
6. ✅ **Performance examples** and memory analysis

### Quick Reference

| Task | Command/Code |
|------|--------------|
| List disciplines | `python -m clink_decomposition.cli --list-disciplines` |
| Decompose expression | `decompose_expression("∀x. P(x)", "linear_algebra")` |
| Multi-discipline | `decompose_multi_discipline(expr, ["disc1", "disc2"])` |
| Generate Lean code | `generate_lean_code(expr, "discipline")` |
| Get discipline info | `get_discipline("linear_algebra").get_description()` |
| Access mappings | `get_discipline("linear_algebra").get_primitive_mappings()` |

---

*Last updated: November 14, 2026*
*Examples version: 1.0*
