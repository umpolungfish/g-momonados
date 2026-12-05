"""
Abstract Algebra Discipline Registers
Maps CLINK primitives to concepts in various abstract algebra disciplines
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class GroupTheoryRegister(TemplateDisciplineRegister):
    """Group Theory - The study of algebraic structures with a single binary operation"""
    
    @classmethod
    def get_name(cls):
        return "group_theory"
    
    @classmethod
    def get_description(cls):
        return "Group Theory - The study of groups and their properties"
    
    def to_lean_imports(self):
        return [
            "Mathlib.GroupTheory.Basic",
            "Mathlib.GroupTheory.Subgroup.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Group Theory definitions for CLINK decomposition

variable {G H : Type*} [Group G] [Group H]

def Subgroup (G : Type*) [Group G] : Type* := Set G

def NormalSubgroup (G : Type*) [Group G] (H : Subgroup G) : Prop := ∀ g ∈ H, ∀ x : G, x * g * x⁻¹ ∈ H

def Homomorphism (G H : Type*) [Group G] [Group H] : Type* := G → H

def Isomorphism (G H : Type*) [Group G] [Group H] : Prop := ∃ f : G → H, Function.Bijective f ∧ IsGroupHom f

def Kernel (f : G → H) [IsGroupHom f] : Subgroup G := {g | f g = 1}

def Image (f : G → H) [IsGroupHom f] : Subgroup H := {f g | g : G}

def QuotientGroup (G : Type*) [Group G] (H : NormalSubgroup G) : Type* := G / H

def SimpleGroup (G : Type*) [Group G] : Prop := ∀ H : NormalSubgroup G, H = ⊥ ∨ H = ⊤
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|G| = n",
                "lean_expression": "Fintype.card G = n",
                "description": "Group G has order n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"H ≤ G",
                "lean_expression": "H ≤ G",
                "description": "H is a subgroup of G",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"H ⊲ G",
                "lean_expression": "H ⊲ G",
                "description": "H is a normal subgroup of G",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(G ≅ H)",
                "lean_expression": "¬Nonempty (G ≃* H)",
                "description": "G and H are not isomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"G is cyclic",
                "lean_expression": "IsCyclic G",
                "description": "G is a cyclic group",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"G/N ≅ H",
                "lean_expression": "G / N ≃* H",
                "description": "Quotient group G/N is isomorphic to H",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀g ∈ G. |g| < ∞",
                "lean_expression": "∀ g : G, orderOf g < ∞",
                "description": "G is a torsion group (all elements have finite order)",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"G × H",
                "lean_expression": "G × H",
                "description": "Direct product of G and H",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"Z(G) = {e} ∧ μ∘δ = id",
                "lean_expression": "Center G = {1} ∧ μ ∘ δ = id",
                "description": "G has trivial center and satisfies Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃g ∈ G. g² = e",
                "lean_expression": "∃ g : G, g ^ 2 = 1",
                "description": "G has an element of order 2",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀g,h ∈ G. type(g) = type(h)",
                "lean_expression": "∀ g h : G, type g = type h",
                "description": "All elements of G have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"G is solvable",
                "lean_expression": "IsSolvable G",
                "description": "G is a solvable group",
                "promoted_atom": "ZWIND",
            },
        }


class RingTheoryRegister(TemplateDisciplineRegister):
    """Ring Theory - The study of algebraic structures with two binary operations"""
    
    @classmethod
    def get_name(cls):
        return "ring_theory"
    
    @classmethod
    def get_description(cls):
        return "Ring Theory - The study of rings, ideals, and modules"
    
    def to_lean_imports(self):
        return [
            "Mathlib.RingTheory.Basic",
            "Mathlib.RingTheory.Ideal.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Ring Theory definitions for CLINK decomposition

variable {R S : Type*} [Ring R] [Ring S]

def Ideal (R : Type*) [Ring R] : Type* := Set R

def Subring (R : Type*) [Ring R] : Type* := Set R

def PrimeIdeal (R : Type*) [Ring R] (I : Ideal R) : Prop := I ≠ ⊤ ∧ ∀ a b : R, a * b ∈ I → a ∈ I ∨ b ∈ I

def MaximalIdeal (R : Type*) [Ring R] (I : Ideal R) : Prop := I ≠ ⊤ ∧ ∀ J : Ideal R, I ⊆ J → J = I ∨ J = ⊤

def RingHomomorphism (R S : Type*) [Ring R] [Ring S] : Type* := R → S

def QuotientRing (R : Type*) [Ring R] (I : Ideal R) : Type* := R / I

def Field (R : Type*) [Ring R] : Prop := ∀ a : R, a ≠ 0 → ∃ b : R, a * b = 1

def IntegralDomain (R : Type*) [Ring R] : Prop := ∀ a b : R, a * b = 0 → a = 0 ∨ b = 0
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"char(R) = p",
                "lean_expression": "Ring.char R = p",
                "description": "Ring R has characteristic p",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"I ⊆ R",
                "lean_expression": "I ≤ R",
                "description": "I is an ideal of R",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"I ⊲ R",
                "lean_expression": "I ⊲ R",
                "description": "I is a prime ideal of R",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(R ≅ S)",
                "lean_expression": "¬Nonempty (R ≃+* S)",
                "description": "R and S are not isomorphic as rings",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"R is Noetherian",
                "lean_expression": "IsNoetherian R",
                "description": "R is a Noetherian ring",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"R/I ≅ S",
                "lean_expression": "R / I ≃+* S",
                "description": "Quotient ring R/I is isomorphic to S",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀r ∈ R. |r| < ∞",
                "lean_expression": "∀ r : R, r ≠ 0 → ∃ n : ℕ, r ^ n = 0",
                "description": "R is a nil ring",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"R ⊕ S",
                "lean_expression": "R ⊕ S",
                "description": "Direct sum of rings R and S",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"R is simple ∧ μ∘δ = id",
                "lean_expression": "IsSimple R ∧ μ ∘ δ = id",
                "description": "R is a simple ring with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃r ∈ R. r² = 1",
                "lean_expression": "∃ r : R, r ^ 2 = 1",
                "description": "R has an element of order 2",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀r,s ∈ R. type(r) = type(s)",
                "lean_expression": "∀ r s : R, type r = type s",
                "description": "All elements of R have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"R is Artinian",
                "lean_expression": "IsArtinian R",
                "description": "R is an Artinian ring",
                "promoted_atom": "ZWIND",
            },
        }


class FieldTheoryRegister(TemplateDisciplineRegister):
    """Field Theory - The study of fields and their extensions"""
    
    @classmethod
    def get_name(cls):
        return "field_theory"
    
    @classmethod
    def get_description(cls):
        return "Field Theory - The study of fields, field extensions, and Galois theory"
    
    def to_lean_imports(self):
        return [
            "Mathlib.FieldTheory.Basic",
            "Mathlib.FieldTheory.Tower",
        ]
    
    def to_lean_definitions(self):
        return """
-- Field Theory definitions for CLINK decomposition

variable {F E K : Type*} [Field F] [Field E] [Field K]

def FieldExtension (F E : Type*) [Field F] [Field E] [Algebra F E] : Prop := True

def Degree (F E : Type*) [Field F] [Field E] [Algebra F E] : ℕ := FiniteDimensional.finrank F E

def Algebraic (F E : Type*) [Field F] [Field E] [Algebra F E] (α : E) : Prop := IsIntegral F α

def Transcendental (F E : Type*) [Field F] [Field E] [Algebra F E] (α : E) : Prop := ¬IsIntegral F α

def Separable (F E : Type*) [Field F] [Field E] [Algebra F E] : Prop := Separable F E

def Normal (F E : Type*) [Field F] [Field E] [Algebra F E] : Prop := Normal F E

def Galois (F E : Type*) [Field F] [Field E] [Algebra F E] : Prop := Normal F E ∧ Separable F E

def SplittingField (F : Type*) [Field F] (p : Polynomial F) : Type* := Polynomial.Splits p → Type*
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"[E:F] = n",
                "lean_expression": "Degree F E = n",
                "description": "Field extension E/F has degree n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"F ≤ E",
                "lean_expression": "F ≤ E",
                "description": "F is a subfield of E",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"E/F is algebraic",
                "lean_expression": "Algebraic F E",
                "description": "E is an algebraic extension of F",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"E/F is transcendental",
                "lean_expression": "Transcendental F E",
                "description": "E is a transcendental extension of F",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"E is algebraically closed",
                "lean_expression": "IsAlgClosed E",
                "description": "E is an algebraically closed field",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"E is a splitting field",
                "lean_expression": "SplittingField F p",
                "description": "E is a splitting field of polynomial p over F",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀α ∈ E. [F(α):F] < ∞",
                "lean_expression": "∀ α : E, FiniteDimensional.finrank F (Algebra.adjoin F {α}) < ∞",
                "description": "All elements of E have finite degree over F",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"E ⊗_F K",
                "lean_expression": "E ⊗[F] K",
                "description": "Tensor product of field extensions",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"E/F is Galois ∧ μ∘δ = id",
                "lean_expression": "Galois F E ∧ μ ∘ δ = id",
                "description": "E/F is a Galois extension with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃σ ∈ Gal(E/F). σ² = id",
                "lean_expression": "∃ σ : GaloisGroup F E, σ ^ 2 = 1",
                "description": "Galois group has an element of order 2",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀α,β ∈ E. [F(α):F] = [F(β):F]",
                "lean_expression": "∀ α β : E, FiniteDimensional.finrank F (Algebra.adjoin F {α}) = FiniteDimensional.finrank F (Algebra.adjoin F {β})",
                "description": "All elements of E have the same degree over F",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"E is perfect",
                "lean_expression": "PerfectField E",
                "description": "E is a perfect field",
                "promoted_atom": "ZWIND",
            },
        }


class GaloisTheoryRegister(TemplateDisciplineRegister):
    """Galois Theory - The study of field extensions through their automorphism groups"""
    
    @classmethod
    def get_name(cls):
        return "galois_theory"
    
    @classmethod
    def get_description(cls):
        return "Galois Theory - The correspondence between field extensions and their Galois groups"
    
    def to_lean_imports(self):
        return [
            "Mathlib.FieldTheory.Galois",
            "Mathlib.GroupTheory.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Galois Theory definitions for CLINK decomposition

variable {F E : Type*} [Field F] [Field E] [Algebra F E]

def GaloisGroup (F E : Type*) [Field F] [Field E] [Algebra F E] [Normal F E] [Separable F E] : Type* := 
  Algebra.Algebra.End F E → Perm (IntermediateField F E)

def FixedField (F E : Type*) [Field F] [Field E] [Algebra F E] (G : Subgroup (GaloisGroup F E)) : IntermediateField F E := 
  {x | ∀ σ ∈ G, σ x = x}

def GaloisCorrespondence (F E : Type*) [Field F] [Field E] [Algebra F E] [Normal F E] [Separable F E] : 
    Subgroup (GaloisGroup F E) ≃ IntermediateField F E := sorry

def SolvableByRadicals (F E : Type*) [Field F] [Field E] [Algebra F E] : Prop := True

def FundamentalTheorem (F E : Type*) [Field F] [Field E] [Algebra F E] [Normal F E] [Separable F E] : 
    IntermediateField F E ≃ Subgroup (GaloisGroup F E) := sorry
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|Gal(E/F)| = n",
                "lean_expression": "Fintype.card (GaloisGroup F E) = n",
                "description": "Galois group of E/F has order n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"H ≤ Gal(E/F)",
                "lean_expression": "H ≤ GaloisGroup F E",
                "description": "H is a subgroup of the Galois group",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"Gal(E/F) ≅ G",
                "lean_expression": "GaloisGroup F E ≃* G",
                "description": "Galois group of E/F is isomorphic to G",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"Gal(E/F) is abelian",
                "lean_expression": "IsAbelian (GaloisGroup F E)",
                "description": "Galois group is abelian (Galois extension is cyclic)",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"Gal(E/F) is solvable",
                "lean_expression": "IsSolvable (GaloisGroup F E)",
                "description": "Galois group is solvable (extension is solvable by radicals)",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"E = Fix(G)",
                "lean_expression": "E = FixedField F E G",
                "description": "E is the fixed field of G",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀H ≤ Gal(E/F). |H| divides |Gal(E/F)|",
                "lean_expression": "∀ H : Subgroup (GaloisGroup F E), Fintype.card H ∣ Fintype.card (GaloisGroup F E)",
                "description": "Lagrange's theorem holds for Galois group",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"Gal(E/F) × Gal(K/L)",
                "lean_expression": "GaloisGroup F E × GaloisGroup L K",
                "description": "Direct product of Galois groups",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"Gal(E/F) is simple ∧ μ∘δ = id",
                "lean_expression": "IsSimple (GaloisGroup F E) ∧ μ ∘ δ = id",
                "description": "Galois group is simple with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃σ ∈ Gal(E/F). σⁿ = id",
                "lean_expression": "∃ σ : GaloisGroup F E, σ ^ n = 1",
                "description": "Galois group has an element of order n",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀σ,τ ∈ Gal(E/F). type(σ) = type(τ)",
                "lean_expression": "∀ σ τ : GaloisGroup F E, type σ = type τ",
                "description": "All automorphisms have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Galois correspondence is bijective",
                "lean_expression": "Function.Bijective (GaloisCorrespondence F E)",
                "description": "Fundamental theorem of Galois theory holds",
                "promoted_atom": "ZWIND",
            },
        }
