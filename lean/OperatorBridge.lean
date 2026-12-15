/-!
  OperatorBridge.lean
  Layer 4 operator-algebra interfaces over explicit operations (no
  Mathlib typeclasses, Init only): finite sums over Fin n, matrix
  multiplication for Int-valued functions, the parity-moat structure
  (Gamma involution with a noncommuting EP Hamiltonian), and the
  Solomonic channel structure (idempotent projector P, one-way
  successor S with S^T S = P and S S^T ≠ 1), with concrete 2x2
  witnesses proved by `decide` over Fin indices. Concrete witnesses
  use Int entries: Rat/Float equality does not reduce reliably in
  the kernel `decide` tactic, Int does.
-/

namespace OperatorBridge

def sumFin : (n : Nat) → (Fin n → Int) → Int
  | 0, _     => 0
  | n + 1, f => f 0 + sumFin n (fun i => f i.succ)

def matMul {n : Nat} (X Y : Fin n → Fin n → Int) : Fin n → Fin n → Int :=
  fun i j => sumFin n (fun k => X i k * Y k j)

def transposeM {n : Nat} (X : Fin n → Fin n → Int) : Fin n → Fin n → Int :=
  fun i j => X j i

def oneMat {n : Nat} : Fin n → Fin n → Int :=
  fun i j => if i = j then 1 else 0

/-- Parity moat over an explicit multiplication: Gamma is an
involution that does not commute with the EP Hamiltonian. -/
structure ParityMoat (A : Type) (mul : A → A → A) (one : A) where
  gamma : A
  hEp : A
  involution : mul gamma gamma = one
  moat_obstruct : mul gamma hEp ≠ mul hEp gamma

/-- Solomonic channel: rank-1 projector P (idempotent), asymmetric
successor S with S^T S = P and S S^T ≠ 1, all pointwise. -/
structure SolomonicChannel (n : Nat) where
  P : Fin n → Fin n → Int
  S : Fin n → Fin n → Int
  idempotent : ∀ i j : Fin n, matMul P P i j = P i j
  one_way_project : ∀ i j : Fin n, matMul (transposeM S) S i j = P i j
  no_backaction : ¬ ∀ i j : Fin n, matMul S (transposeM S) i j = oneMat i j

/-- Swap matrix on Fin 2. -/
def swap2 : Fin 2 → Fin 2 → Int :=
  fun i j => if i = j then 0 else 1

/-- Diagonal (1, -1) Hamiltonian witness. -/
def diag2 : Fin 2 → Fin 2 → Int :=
  fun i j => if i = j then (if i = 0 then 1 else -1) else 0

theorem swap2_involution :
    ∀ i j : Fin 2, matMul swap2 swap2 i j = oneMat i j := by decide

theorem swap2_moat_obstructs :
    ¬ ∀ i j : Fin 2, matMul swap2 diag2 i j = matMul diag2 swap2 i j := by
  decide

def parityMoatExample : ParityMoat (Fin 2 → Fin 2 → Int) matMul oneMat where
  gamma := swap2
  hEp := diag2
  involution := by
    funext i j
    exact swap2_involution i j
  moat_obstruct := by
    intro h
    exact swap2_moat_obstructs (fun i j => by
      have := congrFun (congrFun h i) j
      exact this)

/-- Projector onto the first coordinate in dimension 2. -/
def proj2 : Fin 2 → Fin 2 → Int :=
  fun i j => if i = 0 ∧ j = 0 then 1 else 0

/-- Shift successor: sends e0 to e1 and e1 to 0. -/
def shift2 : Fin 2 → Fin 2 → Int :=
  fun i j => if i = 1 ∧ j = 0 then 1 else 0

def channelExample : SolomonicChannel 2 where
  P := proj2
  S := shift2
  idempotent := by decide
  one_way_project := by decide
  no_backaction := by decide

end OperatorBridge
