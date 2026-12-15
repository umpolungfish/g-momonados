/-!
  Trilattice.lean
  Layer 1 core algebraic kernel: SIXTEEN_3 as BitVec 4 with bits
  N=1, T=2, F=4, B=8; three independent partial orders; inclosure
  operator Inc with re-entry dilation R; the 7-step Inclosure ascent
  [8, 0, 1, 3, 7, 15, 8]; carrier-mirrored delta/mu split-fuse with
  mu (delta x) = x. Pure Lean 4 Init, zero imports beyond Init,
  everything below checked by `decide` over the 16 states.
-/

namespace Trilattice

abbrev Belnap16 := BitVec 4

/-- Information order: subset inclusion. Bottom 0, top 15 = [B]. -/
def leI (x y : Belnap16) : Bool := (x &&& y) == x

/-- Truth order: {T, B} grows (mask 1010), {F, N} shrinks (mask 0101). -/
def leT (x y : Belnap16) : Bool :=
  (((x &&& 0b1010) &&& (y &&& 0b1010)) == (x &&& 0b1010)) &&
  (((y &&& 0b0101) &&& (x &&& 0b0101)) == (y &&& 0b0101))

/-- Falsity order: {F, B} grows (mask 1100), {T, N} shrinks (mask 0011). -/
def leF (x y : Belnap16) : Bool :=
  (((x &&& 0b1100) &&& (y &&& 0b1100)) == (x &&& 0b1100)) &&
  (((y &&& 0b0011) &&& (x &&& 0b0011)) == (y &&& 0b0011))

theorem leI_refl : ∀ x : Belnap16, leI x x = true := by decide
theorem leI_trans : ∀ x y z : Belnap16, leI x y = true → leI y z = true →
    leI x z = true := by decide
theorem leI_antisymm : ∀ x y : Belnap16, leI x y = true → leI y x = true →
    x = y := by decide

theorem leT_refl : ∀ x : Belnap16, leT x x = true := by decide
theorem leT_trans : ∀ x y z : Belnap16, leT x y = true → leT y z = true →
    leT x z = true := by decide
theorem leT_antisymm : ∀ x y : Belnap16, leT x y = true → leT y x = true →
    x = y := by decide

theorem leF_refl : ∀ x : Belnap16, leF x x = true := by decide
theorem leF_trans : ∀ x y z : Belnap16, leF x y = true → leF y z = true →
    leF x z = true := by decide
theorem leF_antisymm : ∀ x y : Belnap16, leF x y = true → leF y x = true →
    x = y := by decide

/-- The three orders are mutually distinct as relations. -/
theorem orders_distinct :
    (¬ ∀ x y : Belnap16, leI x y = leT x y) ∧
    (¬ ∀ x y : Belnap16, leI x y = leF x y) ∧
    (¬ ∀ x y : Belnap16, leT x y = leF x y) := by decide

theorem leI_not_leT : ∃ x y : Belnap16, leI x y = true ∧ leT x y = false := by
  decide
theorem leT_not_leI : ∃ x y : Belnap16, leT x y = true ∧ leI x y = false := by
  decide
theorem leI_not_leF : ∃ x y : Belnap16, leI x y = true ∧ leF x y = false := by
  decide
theorem leF_not_leI : ∃ x y : Belnap16, leF x y = true ∧ leI x y = false := by
  decide
theorem leT_not_leF : ∃ x y : Belnap16, leT x y = true ∧ leF x y = false := by
  decide
theorem leF_not_leT : ∃ x y : Belnap16, leF x y = true ∧ leT x y = false := by
  decide

/-- Inclosure operator: rotate the first argument and join the second.
Non-commutative; the full state [B] = 15 is a fixed point. -/
def inc (a b : Belnap16) : Belnap16 := (a.rotateLeft 1) ||| b

theorem inc_noncommutative :
    ∃ a b : Belnap16, inc a b ≠ inc b a := by decide

theorem inc_self_ne_zero : ∀ x : Belnap16, x ≠ 0 → inc x x ≠ 0 := by decide

theorem inc_top_fixed : inc 15 15 = 15 := by decide

/-- Re-entry dilation R(x) = x | x<<1 | x<<2 | x<<3 (shift, not rotate):
bits propagate upward to the lowest-set-bit pattern, hence idempotent. -/
def rej (x : Belnap16) : Belnap16 :=
  x ||| (x <<< 1) ||| (x <<< 2) ||| (x <<< 3)

theorem rej_idempotent : ∀ x : Belnap16, rej (rej x) = rej x := by decide

theorem rej_zero : rej 0 = 0 := by decide

theorem rej_top : rej 15 = 15 := by decide

/-- The 7-step Inclosure ascent {B}→{∅}→{N}→{N,T}→{N,T,F}→[B]→{B}. -/
def walk : List Belnap16 := [8, 0, 1, 3, 7, 15, 8]

theorem walk_ascent :
    leI 0 1 = true ∧ leI 1 3 = true ∧ leI 3 7 = true ∧ leI 7 15 = true := by
  decide

theorem walk_length : walk.length = 7 := rfl

/-- Polarity twist on bits: swaps T (0010) and F (0100), fixes N, B. -/
def twist (z : Belnap16) : Belnap16 :=
  ((z &&& 0b0010) <<< 1) ||| ((z &&& 0b0100) >>> 1) ||| (z &&& 0b1001)

/-- Carrier delta16 in bitmask form: truth part (T, B) and twisted
falsity part (N, F). Mirrors P4raShtukaCarrier.delta16. -/
def delta (x : Belnap16) : Belnap16 × Belnap16 :=
  (x &&& 0b1010, twist (x &&& 0b0101))

/-- Carrier mu16 in bitmask form: N from twisted second component,
T and B from first, F from twisted second. -/
def mu (p : Belnap16 × Belnap16) : Belnap16 :=
  let b := twist p.2
  (b &&& 0b0001) ||| (p.1 &&& 0b0010) ||| (b &&& 0b0100) ||| (p.1 &&& 0b1000)

/-- Frobenius round trip on the carrier split: mu (delta x) = x. -/
theorem mu_delta_id : ∀ x : Belnap16, mu (delta x) = x := by decide

end Trilattice
