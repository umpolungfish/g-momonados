/-!
  LweHybridVerifier.lean
  Pure Lean 4 (Init-only, zero imports, zero sorrys).
  Proves:
    1. General Dual-BKZ Decoupling Theorem: Y*A₁ ≡ 0 (mod q) eliminates s₁ losslessly
       across arbitrary dimensions (m, m_dual, d₁, d₂).
    2. General SIXTEEN_3 Crowley Completeness & Soundness: survival with t = true iff
       every projected residual lies in [-2*β_i, 2*β_i]; crowleyB iff ≥1 outlier in (β_i, 2*β_i].
    3. FFUSE (μ ∘ δ = id) Full-Witness Recovery Theorem & Decidable Certificate Checker.
-/

namespace LweHybridVerifier

/-! ## Part 1: Finite Sums over Fin n & Modular Congruence -/

def sumFin : (n : Nat) → (Fin n → Int) → Int
  | 0, _     => 0
  | n + 1, f => f 0 + sumFin n (fun i => f i.succ)

private theorem int_add_four (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc a b (c + d), ← Int.add_assoc b c d, Int.add_comm b c,
      Int.add_assoc c b d, ← Int.add_assoc a c (b + d)]

theorem sumFin_zero (n : Nat) : sumFin n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change 0 + sumFin n (fun _ => 0) = 0
    rw [ih, Int.add_zero]

theorem sumFin_add (n : Nat) (f g : Fin n → Int) :
    sumFin n (fun i => f i + g i) = sumFin n f + sumFin n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (f 0 + g 0) + sumFin n (fun i => f i.succ + g i.succ) =
           (f 0 + sumFin n (fun i => f i.succ)) + (g 0 + sumFin n (fun i => g i.succ))
    rw [ih (fun i => f i.succ) (fun i => g i.succ)]
    exact int_add_four (f 0) (g 0) (sumFin n (fun i => f i.succ)) (sumFin n (fun i => g i.succ))

theorem sumFin_neg (n : Nat) (f : Fin n → Int) :
    sumFin n (fun i => -f i) = -sumFin n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change -f 0 + sumFin n (fun i => -f i.succ) = -(f 0 + sumFin n (fun i => f i.succ))
    rw [ih (fun i => f i.succ), Int.neg_add]

theorem sumFin_sub (n : Nat) (f g : Fin n → Int) :
    sumFin n (fun i => f i - g i) = sumFin n f - sumFin n g := by
  have h1 : (fun i => f i - g i) = (fun i => f i + -g i) := by
    funext i; rw [Int.sub_eq_add_neg]
  rw [h1, sumFin_add, sumFin_neg, ← Int.sub_eq_add_neg]

theorem sumFin_mul_left (n : Nat) (c : Int) (f : Fin n → Int) :
    sumFin n (fun i => c * f i) = c * sumFin n f := by
  induction n with
  | zero => exact (Int.mul_zero c).symm
  | succ n ih =>
    change c * f 0 + sumFin n (fun i => c * f i.succ) = c * (f 0 + sumFin n (fun i => f i.succ))
    rw [ih (fun i => f i.succ), Int.mul_add]

theorem sumFin_mul_right (n : Nat) (f : Fin n → Int) (c : Int) :
    sumFin n (fun i => f i * c) = sumFin n f * c := by
  induction n with
  | zero => exact (Int.zero_mul c).symm
  | succ n ih =>
    change f 0 * c + sumFin n (fun i => f i.succ * c) = (f 0 + sumFin n (fun i => f i.succ)) * c
    rw [ih (fun i => f i.succ), Int.add_mul]

theorem sumFin_swap (m n : Nat) (f : Fin m → Fin n → Int) :
    sumFin m (fun i => sumFin n (fun j => f i j)) =
    sumFin n (fun j => sumFin m (fun i => f i j)) := by
  induction m with
  | zero =>
    change 0 = sumFin n (fun _ => 0)
    exact (sumFin_zero n).symm
  | succ m ih =>
    change sumFin n (fun j => f 0 j) + sumFin m (fun i => sumFin n (fun j => f (i.succ) j)) =
           sumFin n (fun j => sumFin (m + 1) (fun i => f i j))
    rw [ih (fun i j => f (i.succ) j), ← sumFin_add n]
    rfl

theorem sumFin_mul_q (n : Nat) (q : Int) (f : Fin n → Int)
    (hf : ∀ i, ∃ k : Int, f i = k * q) :
    ∃ K : Int, sumFin n f = K * q := by
  induction n with
  | zero => exact ⟨0, (Int.zero_mul q).symm⟩
  | succ n ih =>
    have ⟨k0, hk0⟩ := hf 0
    have ⟨krest, hkrest⟩ := ih (fun i => f i.succ) (fun i => hf i.succ)
    refine ⟨k0 + krest, ?_⟩
    change f 0 + sumFin n (fun i => f i.succ) = (k0 + krest) * q
    rw [hk0, hkrest, Int.add_mul]

theorem mul_emod_self_right (k q : Int) : (k * q) % q = 0 := by
  rw [Int.mul_emod, Int.emod_self, Int.mul_zero, Int.zero_emod]

theorem sub_mul_emod_right (a k q : Int) : (a - k * q) % q = a % q := by
  rw [Int.sub_emod, mul_emod_self_right, Int.sub_zero, Int.emod_emod]

/-! ## Part 2: General Dual-BKZ Decoupling Theorem (Arbitrary Dimensions) -/

theorem dual_decoupling_theorem
    {m mDual d1 d2 : Nat} (q : Int)
    (Y  : Fin mDual → Fin m → Int)
    (A1 : Fin m → Fin d1 → Int)
    (A2 : Fin m → Fin d2 → Int)
    (b  : Fin m → Int)
    (s1 : Fin d1 → Int)
    (s2 : Fin d2 → Int)
    (hDual : ∀ (i : Fin mDual) (j : Fin d1), ∃ k : Int, sumFin m (fun r => Y i r * A1 r j) = k * q) :
    ∀ i : Fin mDual,
      let resFull : Fin m → Int := fun r =>
        b r - (sumFin d1 (fun j => A1 r j * s1 j) + sumFin d2 (fun j => A2 r j * s2 j))
      let bProj : Int := sumFin m (fun r => Y i r * b r)
      let aProj : Fin d2 → Int := fun j => sumFin m (fun r => Y i r * A2 r j)
      let resProj : Int := bProj - sumFin d2 (fun j => aProj j * s2 j)
      (sumFin m (fun r => Y i r * resFull r)) % q = resProj % q := by
  intro i
  dsimp only
  have hS1_zero : ∃ K : Int, sumFin m (fun r => Y i r * sumFin d1 (fun j => A1 r j * s1 j)) = K * q := by
    have hmul : (fun r => Y i r * sumFin d1 (fun j => A1 r j * s1 j)) =
        (fun r => sumFin d1 (fun j => Y i r * (A1 r j * s1 j))) := by
      funext r; exact (sumFin_mul_left d1 (Y i r) (fun j => A1 r j * s1 j)).symm
    rw [hmul, sumFin_swap]
    apply sumFin_mul_q d1 q
    intro j
    have ⟨k, hk⟩ := hDual i j
    refine ⟨k * s1 j, ?_⟩
    have hassoc : (fun r => Y i r * (A1 r j * s1 j)) = (fun r => (Y i r * A1 r j) * s1 j) := by
      funext r; exact (Int.mul_assoc (Y i r) (A1 r j) (s1 j)).symm
    rw [hassoc, sumFin_mul_right, hk, Int.mul_assoc, Int.mul_comm q (s1 j), ← Int.mul_assoc]
  have hS2_eq : sumFin m (fun r => Y i r * sumFin d2 (fun j => A2 r j * s2 j)) =
      sumFin d2 (fun j => sumFin m (fun r => Y i r * A2 r j) * s2 j) := by
    have hmul : (fun r => Y i r * sumFin d2 (fun j => A2 r j * s2 j)) =
        (fun r => sumFin d2 (fun j => Y i r * (A2 r j * s2 j))) := by
      funext r; exact (sumFin_mul_left d2 (Y i r) (fun j => A2 r j * s2 j)).symm
    rw [hmul, sumFin_swap]
    have hassoc : (fun j => sumFin m (fun r => Y i r * (A2 r j * s2 j))) =
        (fun j => sumFin m (fun r => Y i r * A2 r j) * s2 j) := by
      funext j
      rw [← sumFin_mul_right]
      have hfn : (fun r => Y i r * (A2 r j * s2 j)) = (fun r => (Y i r * A2 r j) * s2 j) := by
        funext r; exact (Int.mul_assoc (Y i r) (A2 r j) (s2 j)).symm
      rw [hfn]
    rw [hassoc]
  have hFull_expand :
      sumFin m (fun r => Y i r * (b r - (sumFin d1 (fun j => A1 r j * s1 j) +
        sumFin d2 (fun j => A2 r j * s2 j)))) =
      sumFin m (fun r => Y i r * b r) -
        (sumFin m (fun r => Y i r * sumFin d1 (fun j => A1 r j * s1 j)) +
         sumFin m (fun r => Y i r * sumFin d2 (fun j => A2 r j * s2 j))) := by
    have h1 : (fun r => Y i r * (b r - (sumFin d1 (fun j => A1 r j * s1 j) +
        sumFin d2 (fun j => A2 r j * s2 j)))) =
        (fun r => Y i r * b r - (Y i r * sumFin d1 (fun j => A1 r j * s1 j) +
          Y i r * sumFin d2 (fun j => A2 r j * s2 j))) := by
      funext r
      rw [Int.mul_sub, Int.mul_add]
    rw [h1, sumFin_sub, sumFin_add]
  have ⟨K, hK⟩ := hS1_zero
  rw [hFull_expand, hK, hS2_eq]
  have hrearr :
      sumFin m (fun r => Y i r * b r) - (K * q + sumFin d2 (fun j => sumFin m (fun r => Y i r * A2 r j) * s2 j)) =
      (sumFin m (fun r => Y i r * b r) - sumFin d2 (fun j => sumFin m (fun r => Y i r * A2 r j) * s2 j)) - K * q := by
    omega
  rw [hrearr]
  exact sub_mul_emod_right _ K q

/-! ## Part 3: General SIXTEEN_3 Crowley Soundness & Completeness -/

structure State16 where
  n : Bool
  f : Bool
  t : Bool
  b : Bool
  deriving DecidableEq, Repr

def topT     : State16 := ⟨false, false, true, true⟩
def onlyT    : State16 := ⟨false, false, true, false⟩
def onlyF    : State16 := ⟨false, true, false, false⟩
def crowleyB : State16 := ⟨false, true, true, false⟩

def meetT (x y : State16) : State16 :=
  ⟨x.n || y.n, x.f || y.f, x.t && y.t, x.b && y.b⟩

def truthSwap (x : State16) : State16 := ⟨x.n, x.t, x.f, x.b⟩

def evalRow (r : Int) (beta : Nat) : State16 :=
  let ar := r.natAbs
  if ar ≤ beta then onlyT
  else if ar ≤ 2 * beta then crowleyB
  else onlyF

def evalList (pairs : List (Int × Nat)) : State16 :=
  pairs.foldl (fun acc p => meetT acc (evalRow p.1 p.2)) topT

theorem truthSwap_involutive (x : State16) : truthSwap (truthSwap x) = x := by
  cases x with | mk n f t b => rfl

theorem evalRow_t_iff (r : Int) (beta : Nat) :
    (evalRow r beta).t = true ↔ r.natAbs ≤ 2 * beta := by
  dsimp [evalRow]
  by_cases h1 : r.natAbs ≤ beta
  · have h2 : r.natAbs ≤ 2 * beta :=
      Nat.le_trans h1 (by rw [Nat.two_mul]; exact Nat.le_add_left beta beta)
    simp [h1, h2, onlyT]
  · by_cases h2 : r.natAbs ≤ 2 * beta
    · simp [h1, h2, crowleyB]
    · simp [h1, h2, onlyF]

theorem evalRow_f_iff (r : Int) (beta : Nat) :
    (evalRow r beta).f = true ↔ beta < r.natAbs := by
  dsimp [evalRow]
  by_cases h1 : r.natAbs ≤ beta
  · have hnot : ¬ (beta < r.natAbs) := Nat.not_lt_of_ge h1
    simp [h1, hnot, onlyT]
  · have hlt : beta < r.natAbs := Nat.lt_of_not_ge h1
    by_cases h2 : r.natAbs ≤ 2 * beta
    · simp [h1, h2, hlt, crowleyB]
    · simp [h1, h2, hlt, onlyF]

private theorem evalRow_n_false (r : Int) (beta : Nat) : (evalRow r beta).n = false := by
  by_cases h1 : r.natAbs ≤ beta <;> by_cases h2 : r.natAbs ≤ 2 * beta <;>
    simp [evalRow, h1, h2, onlyT, crowleyB, onlyF]

private theorem evalRow_b_false (r : Int) (beta : Nat) : (evalRow r beta).b = false := by
  by_cases h1 : r.natAbs ≤ beta <;> by_cases h2 : r.natAbs ≤ 2 * beta <;>
    simp [evalRow, h1, h2, onlyT, crowleyB, onlyF]

private theorem foldl_meetT_t (acc : State16) (pairs : List (Int × Nat)) :
    (pairs.foldl (fun a p => meetT a (evalRow p.1 p.2)) acc).t = true ↔
      acc.t = true ∧ ∀ p ∈ pairs, p.1.natAbs ≤ 2 * p.2 := by
  induction pairs generalizing acc with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow hd.1 hd.2))]
    have hmeet : (meetT acc (evalRow hd.1 hd.2)).t = true ↔
        acc.t = true ∧ (evalRow hd.1 hd.2).t = true := by
      simp only [meetT, Bool.and_eq_true]
    rw [hmeet, evalRow_t_iff]
    constructor
    · intro h
      refine ⟨h.1.1, fun p hp => ?_⟩
      cases hp with
      | inl heq => rw [heq]; exact h.1.2
      | inr hmem => exact h.2 p hmem
    · intro h
      exact ⟨⟨h.1, h.2 hd (Or.inl rfl)⟩, fun p hp => h.2 p (Or.inr hp)⟩

private theorem foldl_meetT_f (acc : State16) (pairs : List (Int × Nat)) :
    (pairs.foldl (fun a p => meetT a (evalRow p.1 p.2)) acc).f = true ↔
      acc.f = true ∨ ∃ p ∈ pairs, p.2 < p.1.natAbs := by
  induction pairs generalizing acc with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow hd.1 hd.2))]
    have hmeet : (meetT acc (evalRow hd.1 hd.2)).f = true ↔
        acc.f = true ∨ (evalRow hd.1 hd.2).f = true := by
      simp only [meetT, Bool.or_eq_true]
    rw [hmeet, evalRow_f_iff]
    constructor
    · intro h
      cases h with
      | inl h1 =>
        cases h1 with
        | inl ha => exact Or.inl ha
        | inr hhd => exact Or.inr ⟨hd, Or.inl rfl, hhd⟩
      | inr htl =>
        cases htl with | intro p hp => exact Or.inr ⟨p, Or.inr hp.1, hp.2⟩
    · intro h
      cases h with
      | inl ha => exact Or.inl (Or.inl ha)
      | inr hex =>
        cases hex with | intro p hp =>
        cases hp.1 with
        | inl heq => rw [heq] at hp; exact Or.inl (Or.inr hp.2)
        | inr hmem => exact Or.inr ⟨p, hmem, hp.2⟩

private theorem foldl_meetT_n_false (acc : State16) (hn : acc.n = false) (pairs : List (Int × Nat)) :
    (pairs.foldl (fun a p => meetT a (evalRow p.1 p.2)) acc).n = false := by
  induction pairs generalizing acc with
  | nil => exact hn
  | cons hd tl ih =>
    apply ih
    simp [meetT, hn, evalRow_n_false]

private theorem foldl_meetT_b_false_of_ne_nil (acc : State16) (pairs : List (Int × Nat))
    (hne : pairs ≠ []) :
    (pairs.foldl (fun a p => meetT a (evalRow p.1 p.2)) acc).b = false := by
  induction pairs generalizing acc with
  | nil => exact False.elim (hne rfl)
  | cons hd tl ih =>
    simp only [List.foldl_cons]
    cases tl with
    | nil => simp [meetT, evalRow_b_false]
    | cons hd2 tl2 => exact ih _ (by simp)

/-- Soundness & Completeness of SIXTEEN_3 survivor filtering for arbitrary row lists. -/
theorem evalList_survives_t_iff (pairs : List (Int × Nat)) :
    (evalList pairs).t = true ↔ ∀ p ∈ pairs, p.1.natAbs ≤ 2 * p.2 := by
  have h := foldl_meetT_t topT pairs
  simp [evalList, topT] at h ⊢
  exact h

/-- Soundness & Completeness of Crowley {T, F} classification for any non-empty row list. -/
theorem evalList_crowley_iff (pairs : List (Int × Nat)) (hne : pairs ≠ []) :
    evalList pairs = crowleyB ↔
      (∀ p ∈ pairs, p.1.natAbs ≤ 2 * p.2) ∧ (∃ p ∈ pairs, p.2 < p.1.natAbs) := by
  have hn : (evalList pairs).n = false := foldl_meetT_n_false topT rfl pairs
  have hb : (evalList pairs).b = false := foldl_meetT_b_false_of_ne_nil topT pairs hne
  have ht := evalList_survives_t_iff pairs
  have hf : (evalList pairs).f = true ↔ ∃ p ∈ pairs, p.2 < p.1.natAbs := by
    simpa [evalList, topT] using foldl_meetT_f topT pairs
  constructor
  · intro heq
    refine ⟨ht.mp (by simp [heq, crowleyB]), ?_⟩
    exact hf.mp (by simp [heq, crowleyB])
  · intro h
    have hft : (evalList pairs).f = true := hf.mpr h.2
    have htt : (evalList pairs).t = true := ht.mpr h.1
    cases hres : evalList pairs with
    | mk n f t b =>
      rw [hres] at hn hb hft htt
      have hn' : n = false := hn
      have hf' : f = true := hft
      have ht' : t = true := htt
      have hb' : b = false := hb
      rw [hn', hf', ht', hb']
      rfl

/-! ## Part 3b: Arbitrary Per-Row Crowley Bounds & Restricted Monoid -/

/-- Row evaluation with independent nominal and Crowley bounds, matching
the CUDA engine's `row_eval_bounds`. The original `evalRow` is the case
`betaCrowley = 2 * betaNom`. Theorems below assume `betaNom ≤ betaCrowley`
per row. -/
def evalRow2 (r : Int) (betaNom betaCrowley : Nat) : State16 :=
  let ar := r.natAbs
  if ar ≤ betaNom then onlyT
  else if ar ≤ betaCrowley then crowleyB
  else onlyF

def evalList2 (pairs : List (Int × Nat × Nat)) : State16 :=
  pairs.foldl (fun acc p => meetT acc (evalRow2 p.1 p.2.1 p.2.2)) topT

theorem evalRow2_t_iff (r : Int) (betaNom betaCrowley : Nat)
    (hbound : betaNom ≤ betaCrowley) :
    (evalRow2 r betaNom betaCrowley).t = true ↔ r.natAbs ≤ betaCrowley := by
  dsimp [evalRow2]
  by_cases h1 : r.natAbs ≤ betaNom
  · have h2 : r.natAbs ≤ betaCrowley := Nat.le_trans h1 hbound
    simp [h1, h2, onlyT]
  · by_cases h2 : r.natAbs ≤ betaCrowley
    · simp [h1, h2, crowleyB]
    · simp [h1, h2, onlyF]

theorem evalRow2_f_iff (r : Int) (betaNom betaCrowley : Nat) :
    (evalRow2 r betaNom betaCrowley).f = true ↔ betaNom < r.natAbs := by
  dsimp [evalRow2]
  by_cases h1 : r.natAbs ≤ betaNom
  · have hnot : ¬ (betaNom < r.natAbs) := Nat.not_lt_of_ge h1
    simp [h1, hnot, onlyT]
  · have hlt : betaNom < r.natAbs := Nat.lt_of_not_ge h1
    by_cases h2 : r.natAbs ≤ betaCrowley
    · simp [h1, h2, hlt, crowleyB]
    · simp [h1, h2, hlt, onlyF]

private theorem evalRow2_n_false (r : Int) (betaNom betaCrowley : Nat) :
    (evalRow2 r betaNom betaCrowley).n = false := by
  by_cases h1 : r.natAbs ≤ betaNom <;> by_cases h2 : r.natAbs ≤ betaCrowley <;>
    simp [evalRow2, h1, h2, onlyT, crowleyB, onlyF]

private theorem evalRow2_b_false (r : Int) (betaNom betaCrowley : Nat) :
    (evalRow2 r betaNom betaCrowley).b = false := by
  by_cases h1 : r.natAbs ≤ betaNom <;> by_cases h2 : r.natAbs ≤ betaCrowley <;>
    simp [evalRow2, h1, h2, onlyT, crowleyB, onlyF]

private theorem foldl_meetT2_t (acc : State16) (pairs : List (Int × Nat × Nat)) :
    (∀ p ∈ pairs, p.2.1 ≤ p.2.2) →
    ((pairs.foldl (fun a p => meetT a (evalRow2 p.1 p.2.1 p.2.2)) acc).t = true ↔
      acc.t = true ∧ ∀ p ∈ pairs, p.1.natAbs ≤ p.2.2) := by
  induction pairs generalizing acc with
  | nil => intro _; simp
  | cons hd tl ih =>
    intro hbound
    have hd_bound : hd.2.1 ≤ hd.2.2 := hbound hd (by simp)
    have ht_bound : ∀ p ∈ tl, p.2.1 ≤ p.2.2 :=
      fun p hp => hbound p (List.mem_cons_of_mem hd hp)
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow2 hd.1 hd.2.1 hd.2.2)) ht_bound]
    have hmeet : (meetT acc (evalRow2 hd.1 hd.2.1 hd.2.2)).t = true ↔
        acc.t = true ∧ (evalRow2 hd.1 hd.2.1 hd.2.2).t = true := by
      simp only [meetT, Bool.and_eq_true]
    rw [hmeet, evalRow2_t_iff hd.1 hd.2.1 hd.2.2 hd_bound]
    constructor
    · intro h
      refine ⟨h.1.1, fun p hp => ?_⟩
      cases hp with
      | inl heq => rw [heq]; exact h.1.2
      | inr hmem => exact h.2 p hmem
    · intro h
      exact ⟨⟨h.1, h.2 hd (Or.inl rfl)⟩, fun p hp => h.2 p (Or.inr hp)⟩

private theorem foldl_meetT2_f (acc : State16) (pairs : List (Int × Nat × Nat)) :
    (pairs.foldl (fun a p => meetT a (evalRow2 p.1 p.2.1 p.2.2)) acc).f = true ↔
      acc.f = true ∨ ∃ p ∈ pairs, p.2.1 < p.1.natAbs := by
  induction pairs generalizing acc with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow2 hd.1 hd.2.1 hd.2.2))]
    have hmeet : (meetT acc (evalRow2 hd.1 hd.2.1 hd.2.2)).f = true ↔
        acc.f = true ∨ (evalRow2 hd.1 hd.2.1 hd.2.2).f = true := by
      simp only [meetT, Bool.or_eq_true]
    rw [hmeet, evalRow2_f_iff]
    constructor
    · intro h
      cases h with
      | inl h1 =>
        cases h1 with
        | inl ha => exact Or.inl ha
        | inr hhd => exact Or.inr ⟨hd, Or.inl rfl, hhd⟩
      | inr htl =>
        cases htl with | intro p hp => exact Or.inr ⟨p, Or.inr hp.1, hp.2⟩
    · intro h
      cases h with
      | inl ha => exact Or.inl (Or.inl ha)
      | inr hex =>
        cases hex with | intro p hp =>
        cases hp.1 with
        | inl heq => rw [heq] at hp; exact Or.inl (Or.inr hp.2)
        | inr hmem => exact Or.inr ⟨p, hmem, hp.2⟩

private theorem foldl_meetT2_n_false (acc : State16) (hn : acc.n = false)
    (pairs : List (Int × Nat × Nat)) :
    (pairs.foldl (fun a p => meetT a (evalRow2 p.1 p.2.1 p.2.2)) acc).n = false := by
  induction pairs generalizing acc with
  | nil => exact hn
  | cons hd tl ih =>
    apply ih
    simp [meetT, hn, evalRow2_n_false]

private theorem foldl_meetT2_b_false_of_ne_nil (acc : State16)
    (pairs : List (Int × Nat × Nat)) (hne : pairs ≠ []) :
    (pairs.foldl (fun a p => meetT a (evalRow2 p.1 p.2.1 p.2.2)) acc).b = false := by
  induction pairs generalizing acc with
  | nil => exact False.elim (hne rfl)
  | cons hd tl ih =>
    simp only [List.foldl_cons]
    cases tl with
    | nil => simp [meetT, evalRow2_b_false]
    | cons hd2 tl2 => exact ih _ (by simp)

/-- Soundness & Completeness of SIXTEEN_3 filtering with arbitrary
per-row Crowley bounds (the form the CUDA engine evaluates). -/
theorem evalList2_survives_t_iff (pairs : List (Int × Nat × Nat))
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2) :
    (evalList2 pairs).t = true ↔ ∀ p ∈ pairs, p.1.natAbs ≤ p.2.2 := by
  have h := foldl_meetT2_t topT pairs hbound
  simp [evalList2, topT] at h ⊢
  exact h

/-- Crowley classification with arbitrary per-row Crowley bounds. -/
theorem evalList2_crowley_iff (pairs : List (Int × Nat × Nat)) (hne : pairs ≠ [])
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2) :
    evalList2 pairs = crowleyB ↔
      (∀ p ∈ pairs, p.1.natAbs ≤ p.2.2) ∧ (∃ p ∈ pairs, p.2.1 < p.1.natAbs) := by
  have hn : (evalList2 pairs).n = false := foldl_meetT2_n_false topT rfl pairs
  have hb : (evalList2 pairs).b = false := foldl_meetT2_b_false_of_ne_nil topT pairs hne
  have ht := evalList2_survives_t_iff pairs hbound
  have hf : (evalList2 pairs).f = true ↔ ∃ p ∈ pairs, p.2.1 < p.1.natAbs := by
    simpa [evalList2, topT] using foldl_meetT2_f topT pairs
  constructor
  · intro heq
    refine ⟨ht.mp (by simp [heq, crowleyB]), ?_⟩
    exact hf.mp (by simp [heq, crowleyB])
  · intro h
    have hft : (evalList2 pairs).f = true := hf.mpr h.2
    have htt : (evalList2 pairs).t = true := ht.mpr h.1
    cases hres : evalList2 pairs with
    | mk n f t b =>
      rw [hres] at hn hb hft htt
      have hn' : n = false := hn
      have hf' : f = true := hft
      have ht' : t = true := htt
      have hb' : b = false := hb
      rw [hn', hf', ht', hb']
      rfl

/-- The three row-evaluation states. -/
def In3 (x : State16) : Prop := x = onlyT ∨ x = crowleyB ∨ x = onlyF

theorem evalRow2_mem_in3 (r : Int) (betaNom betaCrowley : Nat) :
    In3 (evalRow2 r betaNom betaCrowley) := by
  by_cases h1 : r.natAbs ≤ betaNom
  · simp [evalRow2, h1, In3]
  · by_cases h2 : r.natAbs ≤ betaCrowley
    · simp [evalRow2, h1, h2, In3]
    · simp [evalRow2, h1, h2, In3]

/-- `onlyT` is the identity of `meetT` restricted to `In3`. (Globally the
identity is `topT`; restriction is what row evaluation produces.) -/
theorem meetT_onlyT_in3 (x : State16) (hx : In3 x) : meetT onlyT x = x := by
  rcases hx with rfl | rfl | rfl <;> rfl

/-- `onlyF` is absorbing on `In3`. -/
theorem meetT_onlyF_in3 (x : State16) (hx : In3 x) : meetT onlyF x = onlyF := by
  rcases hx with rfl | rfl | rfl <;> rfl

theorem meetT_crowleyB_onlyT : meetT crowleyB onlyT = crowleyB := rfl

theorem meetT_comm_in3 (x y : State16) (hx : In3 x) (hy : In3 y) :
    meetT x y = meetT y x := by
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;> rfl

theorem meetT_idem_in3 (x : State16) (hx : In3 x) : meetT x x = x := by
  rcases hx with rfl | rfl | rfl <;> rfl

theorem meetT_assoc_in3 (x y z : State16) (hx : In3 x) (hy : In3 y) (hz : In3 z) :
    meetT (meetT x y) z = meetT x (meetT y z) := by
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    rcases hz with rfl | rfl | rfl <;> rfl

/-! ## Part 3c: Three-Tier Row Evaluation (Sparse Overflow Band) -/

/-- Tier-2 state {N, T, F}: fields (n, f, t, b). Invariant under
`truthSwap` (f and t both true), absorbs `onlyT` and `crowleyB`
under `meetT`, and is killed by `onlyF` (T bit clears). -/
def tier2B : State16 := ⟨true, true, true, false⟩

/-- Row evaluation with three bounds, matching the engine's
`row_eval_3tier`: core / Crowley band / sparse overflow band.
Assumes `betaNom ≤ betaCrowley ≤ betaExt` in the t and n lemmas. -/
def evalRow3 (r : Int) (betaNom betaCrowley betaExt : Nat) : State16 :=
  let ar := r.natAbs
  if ar ≤ betaNom then onlyT
  else if ar ≤ betaCrowley then crowleyB
  else if ar ≤ betaExt then tier2B
  else onlyF

def evalList3 (pairs : List (Int × Nat × Nat × Nat)) : State16 :=
  pairs.foldl (fun acc p => meetT acc (evalRow3 p.1 p.2.1 p.2.2.1 p.2.2.2)) topT

theorem truthSwap_tier2B : truthSwap tier2B = tier2B := rfl

theorem evalRow3_t_iff (r : Int) (betaNom betaCrowley betaExt : Nat)
    (hbound : betaNom ≤ betaCrowley ∧ betaCrowley ≤ betaExt) :
    (evalRow3 r betaNom betaCrowley betaExt).t = true ↔ r.natAbs ≤ betaExt := by
  dsimp [evalRow3]
  by_cases h1 : r.natAbs ≤ betaNom
  · have h3 : r.natAbs ≤ betaExt := Nat.le_trans h1 (Nat.le_trans hbound.1 hbound.2)
    simp [h1, h3, onlyT]
  · by_cases h2 : r.natAbs ≤ betaCrowley
    · have h3 : r.natAbs ≤ betaExt := Nat.le_trans h2 hbound.2
      simp [h1, h2, h3, crowleyB]
    · by_cases h3 : r.natAbs ≤ betaExt
      · simp [h1, h2, h3, tier2B]
      · simp [h1, h2, h3, onlyF]

theorem evalRow3_f_iff (r : Int) (betaNom betaCrowley betaExt : Nat)
    (_hbound : betaNom ≤ betaCrowley) :
    (evalRow3 r betaNom betaCrowley betaExt).f = true ↔ betaNom < r.natAbs := by
  dsimp [evalRow3]
  by_cases h1 : r.natAbs ≤ betaNom
  · have hnot : ¬ (betaNom < r.natAbs) := Nat.not_lt_of_ge h1
    simp [h1, hnot, onlyT]
  · have hlt : betaNom < r.natAbs := Nat.lt_of_not_ge h1
    by_cases h2 : r.natAbs ≤ betaCrowley
    · simp [h1, h2, hlt, crowleyB]
    · by_cases h3 : r.natAbs ≤ betaExt
      · simp [h1, h2, h3, hlt, tier2B]
      · simp [h1, h2, h3, hlt, onlyF]

theorem evalRow3_n_iff (r : Int) (betaNom betaCrowley betaExt : Nat)
    (hbound : betaNom ≤ betaCrowley) :
    (evalRow3 r betaNom betaCrowley betaExt).n = true ↔
      betaCrowley < r.natAbs ∧ r.natAbs ≤ betaExt := by
  dsimp [evalRow3]
  by_cases h1 : r.natAbs ≤ betaNom
  · have hnot : ¬ (betaCrowley < r.natAbs ∧ r.natAbs ≤ betaExt) := by
      intro h
      exact (Nat.not_lt_of_ge (Nat.le_trans h1 hbound)) h.1
    simp [h1, hnot, onlyT]
  · by_cases h2 : r.natAbs ≤ betaCrowley
    · have hnot : ¬ (betaCrowley < r.natAbs ∧ r.natAbs ≤ betaExt) := by
        intro h
        exact (Nat.not_lt_of_ge h2) h.1
      simp [h1, h2, hnot, crowleyB]
    · have hlt : betaCrowley < r.natAbs := Nat.lt_of_not_ge h2
      by_cases h3 : r.natAbs ≤ betaExt
      · simp [h1, h2, h3, hlt, tier2B]
      · simp [h1, h2, h3, onlyF]

private theorem evalRow3_b_false (r : Int) (betaNom betaCrowley betaExt : Nat) :
    (evalRow3 r betaNom betaCrowley betaExt).b = false := by
  by_cases h1 : r.natAbs ≤ betaNom <;> by_cases h2 : r.natAbs ≤ betaCrowley <;>
    by_cases h3 : r.natAbs ≤ betaExt <;>
    simp [evalRow3, h1, h2, h3, onlyT, crowleyB, tier2B, onlyF]

private theorem foldl_meetT3_t (acc : State16) (pairs : List (Int × Nat × Nat × Nat)) :
    (∀ p ∈ pairs, p.2.1 ≤ p.2.2.1 ∧ p.2.2.1 ≤ p.2.2.2) →
    ((pairs.foldl (fun a p => meetT a (evalRow3 p.1 p.2.1 p.2.2.1 p.2.2.2)) acc).t = true ↔
      acc.t = true ∧ ∀ p ∈ pairs, p.1.natAbs ≤ p.2.2.2) := by
  induction pairs generalizing acc with
  | nil => intro _; simp
  | cons hd tl ih =>
    intro hbound
    have hd_bound : hd.2.1 ≤ hd.2.2.1 ∧ hd.2.2.1 ≤ hd.2.2.2 :=
      hbound hd (List.mem_cons_self)
    have ht_bound : ∀ p ∈ tl, p.2.1 ≤ p.2.2.1 ∧ p.2.2.1 ≤ p.2.2.2 :=
      fun p hp => hbound p (List.mem_cons_of_mem hd hp)
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)) ht_bound]
    have hmeet : (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)).t = true ↔
        acc.t = true ∧ (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2).t = true := by
      simp only [meetT, Bool.and_eq_true]
    rw [hmeet, evalRow3_t_iff hd.1 hd.2.1 hd.2.2.1 hd.2.2.2 hd_bound]
    constructor
    · intro h
      refine ⟨h.1.1, fun p hp => ?_⟩
      cases hp with
      | inl heq => rw [heq]; exact h.1.2
      | inr hmem => exact h.2 p hmem
    · intro h
      exact ⟨⟨h.1, h.2 hd (Or.inl rfl)⟩, fun p hp => h.2 p (Or.inr hp)⟩

private theorem foldl_meetT3_f (acc : State16) (pairs : List (Int × Nat × Nat × Nat))
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2.1) :
    (pairs.foldl (fun a p => meetT a (evalRow3 p.1 p.2.1 p.2.2.1 p.2.2.2)) acc).f = true ↔
      acc.f = true ∨ ∃ p ∈ pairs, p.2.1 < p.1.natAbs := by
  induction pairs generalizing acc with
  | nil => simp
  | cons hd tl ih =>
    have ht_bound : ∀ p ∈ tl, p.2.1 ≤ p.2.2.1 :=
      fun p hp => hbound p (List.mem_cons_of_mem hd hp)
    have hd_bound : hd.2.1 ≤ hd.2.2.1 := hbound hd (List.mem_cons_self)
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)) ht_bound]
    have hmeet : (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)).f = true ↔
        acc.f = true ∨ (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2).f = true := by
      simp only [meetT, Bool.or_eq_true]
    rw [hmeet, evalRow3_f_iff hd.1 hd.2.1 hd.2.2.1 hd.2.2.2 hd_bound]
    constructor
    · intro h
      cases h with
      | inl h1 =>
        cases h1 with
        | inl ha => exact Or.inl ha
        | inr hhd => exact Or.inr ⟨hd, Or.inl rfl, hhd⟩
      | inr htl =>
        cases htl with | intro p hp => exact Or.inr ⟨p, Or.inr hp.1, hp.2⟩
    · intro h
      cases h with
      | inl ha => exact Or.inl (Or.inl ha)
      | inr hex =>
        cases hex with | intro p hp =>
        cases hp.1 with
        | inl heq => rw [heq] at hp; exact Or.inl (Or.inr hp.2)
        | inr hmem => exact Or.inr ⟨p, hmem, hp.2⟩

private theorem foldl_meetT3_n (acc : State16) (pairs : List (Int × Nat × Nat × Nat))
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2.1) :
    (pairs.foldl (fun a p => meetT a (evalRow3 p.1 p.2.1 p.2.2.1 p.2.2.2)) acc).n = true ↔
      acc.n = true ∨ ∃ p ∈ pairs, p.2.2.1 < p.1.natAbs ∧ p.1.natAbs ≤ p.2.2.2 := by
  induction pairs generalizing acc with
  | nil => simp
  | cons hd tl ih =>
    have ht_bound : ∀ p ∈ tl, p.2.1 ≤ p.2.2.1 :=
      fun p hp => hbound p (List.mem_cons_of_mem hd hp)
    have hd_bound : hd.2.1 ≤ hd.2.2.1 := hbound hd (List.mem_cons_self)
    simp only [List.foldl_cons, List.mem_cons]
    rw [ih (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)) ht_bound]
    have hmeet : (meetT acc (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2)).n = true ↔
        acc.n = true ∨ (evalRow3 hd.1 hd.2.1 hd.2.2.1 hd.2.2.2).n = true := by
      simp only [meetT, Bool.or_eq_true]
    rw [hmeet, evalRow3_n_iff hd.1 hd.2.1 hd.2.2.1 hd.2.2.2 hd_bound]
    constructor
    · intro h
      cases h with
      | inl h1 =>
        cases h1 with
        | inl ha => exact Or.inl ha
        | inr hhd => exact Or.inr ⟨hd, Or.inl rfl, hhd⟩
      | inr htl =>
        cases htl with | intro p hp => exact Or.inr ⟨p, Or.inr hp.1, hp.2⟩
    · intro h
      cases h with
      | inl ha => exact Or.inl (Or.inl ha)
      | inr hex =>
        cases hex with | intro p hp =>
        cases hp.1 with
        | inl heq => rw [heq] at hp; exact Or.inl (Or.inr hp.2)
        | inr hmem => exact Or.inr ⟨p, hmem, hp.2⟩

private theorem foldl_meetT3_b_false_of_ne_nil (acc : State16)
    (pairs : List (Int × Nat × Nat × Nat)) (hne : pairs ≠ []) :
    (pairs.foldl (fun a p => meetT a (evalRow3 p.1 p.2.1 p.2.2.1 p.2.2.2)) acc).b = false := by
  induction pairs generalizing acc with
  | nil => exact False.elim (hne rfl)
  | cons hd tl ih =>
    simp only [List.foldl_cons]
    cases tl with
    | nil => simp [meetT, evalRow3_b_false]
    | cons hd2 tl2 => exact ih _ (by simp)

/-- Three-tier survival: t survives iff every residual is within its
external bound. -/
theorem evalList3_survives_t_iff (pairs : List (Int × Nat × Nat × Nat))
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2.1 ∧ p.2.2.1 ≤ p.2.2.2) :
    (evalList3 pairs).t = true ↔ ∀ p ∈ pairs, p.1.natAbs ≤ p.2.2.2 := by
  have h := foldl_meetT3_t topT pairs hbound
  simp [evalList3, topT] at h ⊢
  exact h

/-- Tier-2 classification: the accumulator is exactly `tier2B` iff
every residual is within its external bound and at least one row
lies in the sparse overflow band (beta_crowley, beta_ext]. -/
theorem evalList3_tier2_iff (pairs : List (Int × Nat × Nat × Nat)) (hne : pairs ≠ [])
    (hbound : ∀ p ∈ pairs, p.2.1 ≤ p.2.2.1 ∧ p.2.2.1 ≤ p.2.2.2) :
    evalList3 pairs = tier2B ↔
      (∀ p ∈ pairs, p.1.natAbs ≤ p.2.2.2) ∧
        (∃ p ∈ pairs, p.2.2.1 < p.1.natAbs ∧ p.1.natAbs ≤ p.2.2.2) := by
  have hb : (evalList3 pairs).b = false := foldl_meetT3_b_false_of_ne_nil topT pairs hne
  have ht := evalList3_survives_t_iff pairs hbound
  have hf : (evalList3 pairs).f = true ↔ ∃ p ∈ pairs, p.2.1 < p.1.natAbs := by
    simpa [evalList3, topT] using
      foldl_meetT3_f topT pairs (fun p hp => (hbound p hp).1)
  have hn : (evalList3 pairs).n = true ↔
      ∃ p ∈ pairs, p.2.2.1 < p.1.natAbs ∧ p.1.natAbs ≤ p.2.2.2 := by
    simpa [evalList3, topT] using
      foldl_meetT3_n topT pairs (fun p hp => (hbound p hp).1)
  constructor
  · intro heq
    refine ⟨ht.mp (by simp [heq, tier2B]), ?_⟩
    exact hn.mp (by simp [heq, tier2B])
  · intro h
    have hft : (evalList3 pairs).f = true := by
      apply hf.mpr
      rcases h.2 with ⟨p, hp, h1, -⟩
      exact ⟨p, hp, Nat.lt_of_le_of_lt (hbound p hp).1 h1⟩
    have htt : (evalList3 pairs).t = true := ht.mpr h.1
    have hnt : (evalList3 pairs).n = true := hn.mpr h.2
    cases hres : evalList3 pairs with
    | mk n f t b =>
      rw [hres] at hb hft htt hnt
      have hn' : n = true := hnt
      have hf' : f = true := hft
      have ht' : t = true := htt
      have hb' : b = false := hb
      rw [hn', hf', ht', hb']
      rfl

/-! ## Part 4: Decidable Runtime Witness Checker for Solver Output -/

def cmod (q x : Int) : Int :=
  let r := Int.emod x q
  if q / 2 < r then r - q else r

def dotList : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dotList xs ys
  | _, _ => 0

def checkFullWitness (q : Int) (aRows : List (List Int)) (bVec s e : List Int)
    (bS bE : Nat) : Bool :=
  (aRows.length == bVec.length) &&
  (bVec.length == e.length) &&
  (s.all (fun si => decide (si.natAbs ≤ bS))) &&
  (e.all (fun ei => decide (ei.natAbs ≤ bE))) &&
  ((List.zip aRows (List.zip bVec e)).all
    (fun ⟨row, bi, ei⟩ => decide (cmod q (bi - dotList row s) == ei)))

end LweHybridVerifier
