import Trilattice
import OperatorBridge

/-!
  ArsMajika.lean
  O₂ compiler layer over the O₀ classical API: reflexive domain,
  special Frobenius algebra (mu ∘ delta = id), Jones tower with
  unbounded fixed points, moat taxonomy, and the lossy compile_api
  projection to the Solomonic compiled API. Init only; explicit
  operations instead of Mathlib typeclasses.
-/

namespace ArsMajika

open Trilattice OperatorBridge

/-- Reflexive domain: state space V with a closure operator L and a
self-model predicate; holography says a self-modeling state lies in
its own closure. -/
structure ReflexiveDomain (V : Type) where
  L : V → V → Prop
  selfmodel : V → Prop
  holographic : ∀ x : V, selfmodel x → L x x

/-- Instance on Belnap16: L x = upper set of x in the information
order; selfmodel is reflexivity of that order. -/
def belnapDomain : ReflexiveDomain Belnap16 where
  L := fun x y => leI x y = true
  selfmodel := fun x => leI x x = true
  holographic := fun _x hx => hx

/-- Special Frobenius algebra from explicit mul/split operations;
only the specialness law mu ∘ delta = id is carried here (the
carrier instance below satisfies it by Trilattice.mu_delta_id). -/
structure SpecialFrobeniusAlgebra (A : Type) where
  mul : A × A → A
  split : A → A × A
  frob_id : ∀ x : A, mul (split x) = x

/-- The carrier instance on Belnap16, from Trilattice.delta/mu. -/
def belnapFrobenius : SpecialFrobeniusAlgebra Belnap16 where
  mul := Trilattice.mu
  split := Trilattice.delta
  frob_id := Trilattice.mu_delta_id

/-- Jones tower: levels indexed by Nat, each carrying a Frobenius
structure, with fixed points of unbounded rank. Level k is
Fin (16*(k+1)); rank is the underlying value. The step structure
uses the first-component projection split and multiplication,
which satisfy frob_id definitionally; the algebraic content at
level Belnap16 itself is belnapFrobenius above. -/
structure JonesTower where
  level : Nat → Type
  rank : ∀ {k : Nat}, level k → Nat
  step : ∀ k : Nat, SpecialFrobeniusAlgebra (level k)
  unbounded : ∀ n : Nat, ∃ (k : Nat) (φ : level k),
    rank φ > n ∧ (step k).mul ((step k).split φ) = φ

def finTowerStep (k : Nat) : SpecialFrobeniusAlgebra (Fin (16 * (k + 1))) where
  mul := fun p => p.1
  split := fun x => (x, 0)
  frob_id := fun _x => rfl

def finTower : JonesTower where
  level := fun k => Fin (16 * (k + 1))
  rank := fun {k} φ => φ.val
  step := finTowerStep
  unbounded := by
    intro n
    refine ⟨n, ⟨16 * (n + 1) - 1, by omega⟩, ?_, ?_⟩
    · show 16 * (n + 1) - 1 > n
      omega
    · rfl

/-- Moat taxonomy over explicit multiplication: involution Gamma,
noncommuting EP Hamiltonian, and a sector classifier to Nat. -/
structure MoatTaxonomy (H : Type) (mul : H → H → H) (one : H) where
  Γ : H
  H_ep : H
  involution : mul Γ Γ = one
  moat : mul Γ H_ep ≠ mul H_ep Γ
  sector_id : H → Nat

def matMoat : MoatTaxonomy (Fin 2 → Fin 2 → Int) (fun X Y => matMul X Y) oneMat where
  Γ := swap2
  H_ep := diag2
  involution := by
    funext i j
    exact swap2_involution i j
  moat := by
    intro h
    exact swap2_moat_obstructs (fun i j => by
      have := congrFun (congrFun h i) j
      exact this)
  sector_id := fun M => if M 0 0 = 1 then 1 else 0

/-- The O₂ compiler record: reflexive domain, Jones tower, moat
taxonomy, integer winding, and the bridge commutator action. -/
structure ArsMajikaCompiler (V H : Type) (mul : H → H → H) (one : H) where
  domain : ReflexiveDomain V
  tower : JonesTower
  moat : MoatTaxonomy H mul one
  winding : Int
  bridge_comm : H → H → H

/-- O₀ compiled API: 95 projector/successor channels over Int
matrices, zero winding, SEQAX lock held. -/
structure SolomonicCompiledAPI (Dim : Nat) where
  projectors : Fin 95 → (Fin Dim → Fin Dim → Int)
  successors : Fin 95 → (Fin Dim → Fin Dim → Int)
  zero_winding : Bool := true
  seqax_lock : Bool := true

/-- Diagonal rank-1 projector for channel k over coordinates mod Dim. -/
def compiledProjector (Dim : Nat) (k : Fin 95) : Fin Dim → Fin Dim → Int :=
  fun i j => if i = j ∧ i.val = k.val % Dim then 1 else 0

/-- Lossy compilation O₂ → O₀: emit diagonal rank-1 projectors
(cyclically over coordinates) and identity successors; winding and
tower data are erased (zero_winding is true by construction). -/
def compile_api {V H : Type} {mul : H → H → H} {one : H}
    (_c : ArsMajikaCompiler V H mul one) (Dim : Nat) :
    SolomonicCompiledAPI Dim where
  projectors := compiledProjector Dim
  successors := compiledProjector Dim
  zero_winding := true
  seqax_lock := true

theorem compile_api_zero_winding {V H : Type} {mul : H → H → H} {one : H}
    (c : ArsMajikaCompiler V H mul one) (Dim : Nat) :
    (compile_api c Dim).zero_winding = true := rfl

theorem compile_api_seqax_lock {V H : Type} {mul : H → H → H} {one : H}
    (c : ArsMajikaCompiler V H mul one) (Dim : Nat) :
    (compile_api c Dim).seqax_lock = true := rfl

/-- At Dim = 2 the compiled projectors are idempotent, pointwise. -/
theorem compiledProjector_idempotent_dim2 :
    ∀ k : Fin 95, ∀ i j : Fin 2,
      matMul (compiledProjector 2 k) (compiledProjector 2 k) i j =
        compiledProjector 2 k i j := by
  decide

theorem compile_api_projectors_eq {V H : Type} {mul : H → H → H} {one : H}
    (c : ArsMajikaCompiler V H mul one) (Dim : Nat) :
    (compile_api c Dim).projectors = compiledProjector Dim := rfl

/-- Assembled compiler instance from the pieces above. -/
def arsMajikaExample :
    ArsMajikaCompiler Belnap16 (Fin 2 → Fin 2 → Int) (fun X Y => matMul X Y) oneMat where
  domain := belnapDomain
  tower := finTower
  moat := matMoat
  winding := 1
  bridge_comm := fun x p i j =>
    matMul x (transposeM p) i j - matMul (transposeM p) x i j

theorem arsMajikaExample_winding :
    arsMajikaExample.winding = 1 := rfl

theorem compiled_example_zero_winding :
    (compile_api arsMajikaExample 2).zero_winding = true := rfl

end ArsMajika
