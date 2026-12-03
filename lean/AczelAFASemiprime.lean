/-
  AczelAFASemiprime.lean
  AFA Hyperset Universe + Solution Lemma + Fixed-Point Semiprime Splitting

  Aczel's anti-foundation universe as the bisimulation quotient of pointed
  graphs, the existence/uniqueness lemma for flat systems of hyperset
  equations, and the factor-extraction theorems for nontrivial fixed points
  of the squaring map on Z/NZ: idempotents e^2 = e and involutions
  u^2 = 1. The Peirce split/join (mu after delta = id) and the Belnap_4
  informational reading close the bridge to SIXTEEN_3.

  Axioms: strictly [propext, Classical.choice, Quot.sound].
-/

import Mathlib

universe u

namespace Imscribing.Millennium.AczelAFASemiprime

/-! ## The AFA hyperset universe -/

/-- A pointed accessible graph representing a non-well-founded set in
Aczel's AFA. -/
structure PointedGraph : Type (u + 1) where
  V : Type u
  root : V
  edge : V → V → Prop

/-- A bisimulation between two pointed graphs. -/
def IsBisim (G₁ G₂ : PointedGraph.{u}) (R : G₁.V → G₂.V → Prop) : Prop :=
  (∀ x₁ x₂, R x₁ x₂ → ∀ y₁, G₁.edge x₁ y₁ → ∃ y₂, G₂.edge x₂ y₂ ∧ R y₁ y₂) ∧
  (∀ x₁ x₂, R x₁ x₂ → ∀ y₂, G₂.edge x₂ y₂ → ∃ y₁, G₁.edge x₁ y₁ ∧ R y₁ y₂)

/-- Rooted bisimilarity between pointed graphs. -/
def Bisimilar (G₁ G₂ : PointedGraph.{u}) : Prop :=
  ∃ R, IsBisim G₁ G₂ R ∧ R G₁.root G₂.root

theorem bisimilar_refl (G : PointedGraph.{u}) : Bisimilar G G := by
  refine ⟨Eq, ⟨?_, ?_⟩, rfl⟩
  · rintro x₁ x₂ rfl y₁ h; exact ⟨y₁, h, rfl⟩
  · rintro x₁ x₂ rfl y₂ h; exact ⟨y₂, h, rfl⟩

theorem bisimilar_symm {G₁ G₂ : PointedGraph.{u}} (h : Bisimilar G₁ G₂) :
    Bisimilar G₂ G₁ := by
  rcases h with ⟨R, ⟨f₁, f₂⟩, hr⟩
  exact ⟨fun x₂ x₁ => R x₁ x₂, ⟨fun x₂ x₁ r y₂ e₂ => f₂ x₁ x₂ r y₂ e₂,
    fun x₂ x₁ r y₁ e₁ => f₁ x₁ x₂ r y₁ e₁⟩, hr⟩

theorem bisimilar_trans {G₁ G₂ G₃ : PointedGraph.{u}}
    (h₁₂ : Bisimilar G₁ G₂) (h₂₃ : Bisimilar G₂ G₃) : Bisimilar G₁ G₃ := by
  rcases h₁₂ with ⟨R₁₂, ⟨f₁₂, b₁₂⟩, hr₁₂⟩
  rcases h₂₃ with ⟨R₂₃, ⟨f₂₃, b₂₃⟩, hr₂₃⟩
  refine ⟨fun x₁ x₃ => ∃ x₂, R₁₂ x₁ x₂ ∧ R₂₃ x₂ x₃, ⟨?_, ?_⟩, ⟨G₂.root, hr₁₂, hr₂₃⟩⟩
  · rintro x₁ x₃ ⟨x₂, r₁₂, r₂₃⟩ y₁ e₁
    obtain ⟨y₂, e₂, ry₁₂⟩ := f₁₂ x₁ x₂ r₁₂ y₁ e₁
    obtain ⟨y₃, e₃, ry₂₃⟩ := f₂₃ x₂ x₃ r₂₃ y₂ e₂
    exact ⟨y₃, e₃, y₂, ry₁₂, ry₂₃⟩
  · rintro x₁ x₃ ⟨x₂, r₁₂, r₂₃⟩ y₃ e₃
    obtain ⟨y₂, e₂, ry₂₃⟩ := b₂₃ x₂ x₃ r₂₃ y₃ e₃
    obtain ⟨y₁, e₁, ry₁₂⟩ := b₁₂ x₁ x₂ r₁₂ y₂ e₂
    exact ⟨y₁, e₁, y₂, ry₁₂, ry₂₃⟩

instance bisimSetoid : Setoid PointedGraph.{u} where
  r := Bisimilar
  iseqv := ⟨bisimilar_refl, bisimilar_symm, bisimilar_trans⟩

/-- Aczel's hyperset universe: pointed graphs modulo bisimilarity. -/
def Hyperset : Type (u + 1) := Quotient bisimSetoid.{u}

/-- Membership on pointed graphs before quotienting. -/
private def pgMem (A B : PointedGraph.{u}) : Prop :=
  ∃ v, B.edge B.root v ∧ Bisimilar A { V := B.V, root := v, edge := B.edge }

private theorem pgMem_respects {A₁ A₂ B₁ B₂ : PointedGraph.{u}}
    (hA : Bisimilar A₁ A₂) (hB : Bisimilar B₁ B₂) :
    pgMem A₁ B₁ ↔ pgMem A₂ B₂ := by
  obtain ⟨R, ⟨fR, bR⟩, rRoot⟩ := hB
  constructor
  · rintro ⟨v₁, e₁, hv₁⟩
    obtain ⟨v₂, e₂, rv⟩ := fR B₁.root B₂.root rRoot v₁ e₁
    refine ⟨v₂, e₂, ?_⟩
    have hD : Bisimilar { V := B₁.V, root := v₁, edge := B₁.edge }
                        { V := B₂.V, root := v₂, edge := B₂.edge } :=
      ⟨R, ⟨fR, bR⟩, rv⟩
    exact bisimilar_trans (bisimilar_trans (bisimilar_symm hA) hv₁) hD
  · rintro ⟨v₂, e₂, hv₂⟩
    obtain ⟨v₁, e₁, rv⟩ := bR B₁.root B₂.root rRoot v₂ e₂
    refine ⟨v₁, e₁, ?_⟩
    have hD : Bisimilar { V := B₁.V, root := v₁, edge := B₁.edge }
                        { V := B₂.V, root := v₂, edge := B₂.edge } :=
      ⟨R, ⟨fR, bR⟩, rv⟩
    exact bisimilar_trans (bisimilar_trans hA hv₂) (bisimilar_symm hD)

/-- Hyperset membership. -/
def Hyperset.mem (a b : Hyperset.{u}) : Prop :=
  Quotient.liftOn₂ a b pgMem
    (fun _ _ _ _ hA hB => propext (pgMem_respects hA hB))

/-- A flat system of hyperset equations over state space `X`:
`sys x y` declares that `X_x` has `X_y` as a member. -/
def FlatSystem (X : Type u) : Type u := X → X → Prop

/-- Canonical solution of a flat system: the pointed graph on `X`. -/
def solveFlat {X : Type u} (sys : FlatSystem X) (x : X) : Hyperset.{u} :=
  Quotient.mk bisimSetoid { V := X, root := x, edge := sys }

/-- Membership in the class of a pointed graph: the members of `⟦G⟧` are
exactly the classes of the subgraphs rooted at the successors of `G.root`.
This is the fundamental characterization of `∈_AFA`. -/
theorem graphMem_iff {G : PointedGraph.{u}} (a : Hyperset.{u}) :
    Hyperset.mem a (Quotient.mk bisimSetoid G)
      ↔ ∃ v, G.edge G.root v ∧
          a = Quotient.mk bisimSetoid { V := G.V, root := v, edge := G.edge } := by
  obtain ⟨A, rfl⟩ := Quotient.exists_rep a
  show pgMem A G ↔ ∃ v, G.edge G.root v ∧ Quotient.mk bisimSetoid A
    = Quotient.mk bisimSetoid { V := G.V, root := v, edge := G.edge }
  constructor
  · rintro ⟨v, hv, hb⟩
    exact ⟨v, hv, Quotient.sound hb⟩
  · rintro ⟨v, hv, he⟩
    exact ⟨v, hv, Quotient.exact he⟩

theorem mem_solveFlat {X : Type u} (sys : FlatSystem X) (x : X) (a : Hyperset.{u}) :
    Hyperset.mem a (solveFlat sys x) ↔ ∃ y, sys x y ∧ a = solveFlat sys y :=
  graphMem_iff a

/-- Coinduction for the hyperset universe: if every member of `a` has a
`Q`-related member of `b` and conversely, then `Q a b` forces `a = b`. This
is the proof engine behind AFA extensionality and the Solution Lemma. -/
theorem hyperset_coind (Q : Hyperset.{u} → Hyperset.{u} → Prop)
    (hQ : ∀ a b, Q a b →
      (∀ c, Hyperset.mem c a → ∃ c', Hyperset.mem c' b ∧ Q c c') ∧
      (∀ c', Hyperset.mem c' b → ∃ c, Hyperset.mem c a ∧ Q c c'))
    {a b : Hyperset.{u}} (h : Q a b) : a = b := by
  obtain ⟨A, rfl⟩ := Quotient.exists_rep a
  obtain ⟨B, rfl⟩ := Quotient.exists_rep b
  refine Quotient.sound ⟨fun v w =>
    Q (Quotient.mk bisimSetoid { V := A.V, root := v, edge := A.edge })
      (Quotient.mk bisimSetoid { V := B.V, root := w, edge := B.edge }),
    ⟨?_, ?_⟩, ?_⟩
  · rintro v w hR v₁ hv₁
    have hm : Hyperset.mem
        (Quotient.mk bisimSetoid { V := A.V, root := v₁, edge := A.edge })
        (Quotient.mk bisimSetoid { V := A.V, root := v, edge := A.edge }) :=
      (graphMem_iff _).mpr ⟨v₁, hv₁, rfl⟩
    obtain ⟨c, hm', hQc⟩ := (hQ _ _ hR).1 _ hm
    obtain ⟨w₁, hw₁, rfl⟩ :=
      (graphMem_iff (G := { V := B.V, root := w, edge := B.edge }) c).mp hm'
    exact ⟨w₁, hw₁, hQc⟩
  · rintro v w hR w₁ hw₁
    have hm : Hyperset.mem
        (Quotient.mk bisimSetoid { V := B.V, root := w₁, edge := B.edge })
        (Quotient.mk bisimSetoid { V := B.V, root := w, edge := B.edge }) :=
      (graphMem_iff _).mpr ⟨w₁, hw₁, rfl⟩
    obtain ⟨c, hm', hQc⟩ := (hQ _ _ hR).2 _ hm
    obtain ⟨v₁, hv₁, rfl⟩ :=
      (graphMem_iff (G := { V := A.V, root := v, edge := A.edge }) c).mp hm'
    exact ⟨v₁, hv₁, hQc⟩
  · exact h

/-- Uniqueness half of Aczel's Solution Lemma: any map solving `sys` in the
membership sense agrees with the canonical solution everywhere. -/
theorem solveFlat_unique {X : Type u} (sys : FlatSystem X) (f : X → Hyperset.{u})
    (hf : ∀ x a, Hyperset.mem a (f x) ↔ ∃ y, sys x y ∧ a = f y) :
    ∀ x, f x = solveFlat sys x := by
  intro x
  refine hyperset_coind (fun a b => ∃ z, a = f z ∧ b = solveFlat sys z) ?_
    ⟨x, rfl, rfl⟩
  rintro a b ⟨z, rfl, rfl⟩
  constructor
  · rintro c hc
    rw [hf z c] at hc
    obtain ⟨y, hxy, rfl⟩ := hc
    refine ⟨solveFlat sys y, ?_, y, rfl, rfl⟩
    rw [mem_solveFlat]
    exact ⟨y, hxy, rfl⟩
  · rintro c' hc'
    rw [mem_solveFlat sys z c'] at hc'
    obtain ⟨y, hxy, rfl⟩ := hc'
    refine ⟨f y, ?_, y, rfl, rfl⟩
    rw [hf z]
    exact ⟨y, hxy, rfl⟩

/-- The Quine atom Ω = {Ω}, realized by the one-state flat system. -/
def quineAtom : Hyperset.{0} := solveFlat (fun (_ _ : Unit) => True) ()

theorem quineAtom_fixed (a : Hyperset.{0}) :
    Hyperset.mem a quineAtom ↔ a = quineAtom := by
  unfold quineAtom
  rw [mem_solveFlat]
  constructor
  · rintro ⟨_, _, rfl⟩; rfl
  · rintro rfl; exact ⟨(), True.intro, rfl⟩

/-! ## Fixed-point factor extraction -/

/-- The shared core of every bridge: a proper divisor of `N` exhibits a
nontrivial factorization `N = g · q`. -/
theorem proper_divisor_factorization {N g : ℕ}
    (hg : 1 < g) (hgd : g ∣ N) (hlt : g < N) :
    ∃ q : ℕ, 1 < q ∧ q < N ∧ g * q = N := by
  have hNpos : 0 < N := by omega
  have hmul : g * (N / g) = N := by rw [Nat.mul_comm]; exact Nat.div_mul_cancel hgd
  refine ⟨N / g, ?_, Nat.div_lt_self hNpos hg, ?_⟩
  · have hq1 : 1 ≤ N / g := Nat.div_pos (Nat.le_of_lt hlt) (by omega)
    by_contra hcon
    have hle1 : N / g ≤ 1 := by omega
    have heq1 : N / g = 1 := Nat.le_antisymm hle1 hq1
    rw [heq1, Nat.mul_one] at hmul
    omega
  · exact hmul

/-- Any nontrivial idempotent fixed point `e² ≡ e (mod N)` (`0 < e < N`,
`e ≠ 1`) strictly splits `N` via `Nat.gcd e N`. -/
theorem factor_of_nontrivial_idempotent {N e : ℕ}
    (hN : 1 < N) (he_pos : 0 < e) (he_lt : e < N) (he_ne1 : e ≠ 1)
    (hidem : (e * e) % N = e) :
    1 < Nat.gcd e N ∧ Nat.gcd e N < N := by
  have hdiv : N ∣ e * (e - 1) := by
    have hmod : (e * e - e) % N = 0 :=
      Nat.sub_mod_eq_zero_of_mod_eq (by rw [hidem, Nat.mod_eq_of_lt he_lt])
    have hee : e * e - e = e * (e - 1) := by
      obtain ⟨k, rfl⟩ : ∃ k, e = k + 1 := ⟨e - 1, by omega⟩
      show (k + 1) * (k + 1) - (k + 1) = (k + 1) * k
      have h2 : (k + 1) * (k + 1) = (k + 1) * k + (k + 1) := by ring
      omega
    rw [hee] at hmod
    exact Nat.dvd_of_mod_eq_zero hmod
  constructor
  · by_contra hle
    have hgcd1 : Nat.gcd e N = 1 := by
      have hpos : 0 < Nat.gcd e N := Nat.gcd_pos_of_pos_left N he_pos
      omega
    have hco : Nat.Coprime N e := by
      rw [Nat.coprime_iff_gcd_eq_one, Nat.gcd_comm]
      exact hgcd1
    have hNdvd : N ∣ e - 1 := hco.dvd_of_dvd_mul_left hdiv
    have hzero : e - 1 = 0 := Nat.eq_zero_of_dvd_of_lt hNdvd (by omega)
    omega
  · have hdvd : Nat.gcd e N ∣ e := Nat.gcd_dvd_left e N
    exact Nat.lt_of_le_of_lt (Nat.le_of_dvd he_pos hdvd) he_lt

/-- Any nontrivial involution fixed point `u² ≡ 1 (mod N)` (`1 < u < N − 1`)
strictly splits `N` via `Nat.gcd (u − 1) N`. -/
theorem factor_of_nontrivial_sqrt_one {N u : ℕ}
    (hN : 2 < N) (hu_gt : 1 < u) (hu_lt : u < N - 1)
    (hsq : (u * u) % N = 1) :
    1 < Nat.gcd (u - 1) N ∧ Nat.gcd (u - 1) N < N := by
  have hid : (u - 1) * (u + 1) = u * u - 1 := by
    obtain ⟨k, rfl⟩ : ∃ k, u = k + 1 := ⟨u - 1, by omega⟩
    show k * (k + 2) = (k + 1) * (k + 1) - 1
    have hkey : k * (k + 2) + 1 = (k + 1) * (k + 1) := by ring
    omega
  have hdiv : N ∣ (u - 1) * (u + 1) := by
    rw [hid]
    apply Nat.dvd_of_mod_eq_zero
    exact Nat.sub_mod_eq_zero_of_mod_eq (by rw [hsq, Nat.mod_eq_of_lt (by omega)])
  constructor
  · by_contra hle
    have hgcd1 : Nat.gcd (u - 1) N = 1 := by
      have hpos : 0 < Nat.gcd (u - 1) N := Nat.gcd_pos_of_pos_left N (by omega)
      omega
    have hco : Nat.Coprime N (u - 1) := by
      rw [Nat.coprime_iff_gcd_eq_one, Nat.gcd_comm]
      exact hgcd1
    have hNdvd : N ∣ u + 1 := hco.dvd_of_dvd_mul_left hdiv
    have hzero : u + 1 = 0 := Nat.eq_zero_of_dvd_of_lt hNdvd (by omega)
    omega
  · have hdvd : Nat.gcd (u - 1) N ∣ u - 1 := Nat.gcd_dvd_left (u - 1) N
    exact Nat.lt_of_le_of_lt (Nat.le_of_dvd (by omega) hdvd) (by omega)

/-- Lossless Peirce split/join: for a complementary pair
`e₁ + e₂ ≡ 1 (mod N)`, folding the split pieces recovers `x`. -/
def peirceSplit (N e₁ e₂ x : ℕ) : ℕ × ℕ :=
  ((e₁ * x) % N, (e₂ * x) % N)

def peirceFold (N : ℕ) (pair : ℕ × ℕ) : ℕ :=
  (pair.1 + pair.2) % N

theorem peirce_mu_comp_delta {N e₁ e₂ x : ℕ}
    (hsum : (e₁ + e₂) % N = 1 % N) :
    peirceFold N (peirceSplit N e₁ e₂ x) = x % N := by
  unfold peirceFold peirceSplit
  calc ((e₁ * x) % N + (e₂ * x) % N) % N
      = (e₁ * x + e₂ * x) % N := (Nat.add_mod _ _ _).symm
    _ = ((e₁ + e₂) * x) % N := by rw [Nat.add_mul]
    _ = (1 * x) % N := Nat.ModEq.mul hsum (Nat.ModEq.refl x)
    _ = x % N := by rw [Nat.one_mul]

/-! ## Bridge I: the idempotent quartet as a Belnap_4 algebra -/

/-- Belnap's four values as the subsets of {true, false}: void N = ∅,
true T = {true}, false F = {false}, both B = {true, false}. -/
abbrev Belnap4 : Type := Finset Bool

/-- The AREV involution: exchange true and false, fix void and both. -/
def arev (s : Belnap4) : Belnap4 := s.image not

theorem arev_involution (s : Belnap4) : arev (arev s) = s := by
  show (s.image not).image not = s
  rw [Finset.image_image]
  have hid : (not : Bool → Bool) ∘ not = id := by
    funext b
    cases b <;> rfl
  rw [hid]
  exact Finset.image_id

theorem arev_fixed_iff (s : Belnap4) : arev s = s ↔ s = ∅ ∨ s = Finset.univ := by
  constructor
  · intro h
    have hmem : ∀ b : Bool, ((!b) ∈ s ↔ b ∈ s) := by
      intro b
      constructor
      · intro hb
        have hb' : b ∈ arev s := Finset.mem_image.mpr ⟨!b, hb, by cases b <;> simp⟩
        rwa [h] at hb'
      · intro hb
        have hb' : (!b) ∈ arev s := Finset.mem_image.mpr ⟨b, hb, by cases b <;> rfl⟩
        rwa [h] at hb'
    rcases Finset.eq_empty_or_nonempty s with h0 | hne
    · exact Or.inl h0
    · right
      obtain ⟨b, hb⟩ := hne
      have hb2 : (!b : Bool) ∈ s := (hmem b).mpr hb
      apply Finset.eq_univ_of_forall
      intro c
      rcases b <;> rcases c <;> simp_all
  · rintro (rfl | rfl)
    · show (∅ : Finset Bool).image not = ∅
      simp
    · show (Finset.univ : Finset Bool).image not = Finset.univ
      ext b
      simp [Finset.mem_image]

/-- The informational state of `x` under a complementary Peirce pair:
the T-arm reads `(e₁ · x) mod N ≠ 0`, the F-arm `(e₂ · x) mod N ≠ 0`. -/
def peirceState (N e₁ e₂ : ℕ) (x : ℕ) : Belnap4 :=
  (if (e₁ * x) % N = 0 then (∅ : Belnap4) else {true}) ∪
  (if (e₂ * x) % N = 0 then (∅ : Belnap4) else {false})

theorem peirceState_zero (N e₁ e₂ : ℕ) : peirceState N e₁ e₂ 0 = ∅ := by
  unfold peirceState
  rw [if_pos (by simp), if_pos (by simp)]
  simp

/-! ## Bridge II/III: coalgebras on the squaring map -/

/-- A deterministic reducer `f` read as a flat system: `X_x = {X_{f x}}`. -/
def selfSystem {α : Type u} (f : α → α) : FlatSystem α := fun x y => y = f x

/-- The pointed graph of the forward orbit of `x` under `f`. -/
def selfGraph {α : Type u} (f : α → α) (x : α) : PointedGraph.{u} :=
  { V := α, root := x, edge := fun a b => b = f a }

/-- Bisimulation classes descend along the deterministic edges: if the
orbits of `x` and `z` start bisimilar, they stay bisimilar one step down.
This is the formal kernel of "bisimulation classes track the orbit". -/
theorem selfGraph_bisim_descend {α : Type u} {f : α → α} {x z : α}
    (h : Bisimilar (selfGraph f x) (selfGraph f z)) :
    Bisimilar (selfGraph f (f x)) (selfGraph f (f z)) := by
  obtain ⟨R, ⟨fR, bR⟩, hR⟩ := h
  refine ⟨fun a b => ∃ x' z', R x' z' ∧ a = f x' ∧ b = f z',
    ⟨?_, ?_⟩, ⟨x, z, hR, rfl, rfl⟩⟩
  · rintro a b ⟨x', z', hR', rfl, rfl⟩ y hy
    obtain ⟨w, hw, hRw⟩ := fR x' z' hR' (f x') rfl
    rw [hw] at hRw
    exact ⟨f (f z'), rfl, f x', f z', hRw, hy, rfl⟩
  · rintro a b ⟨x', z', hR', rfl, rfl⟩ y' hy'
    obtain ⟨w, hw, hRw⟩ := bR x' z' hR' (f z') rfl
    rw [hw] at hRw
    exact ⟨f (f x'), rfl, f x', f z', hRw, rfl, hy'⟩

/-- The inverse-squaring flat system on the multiplicative population of
`ZMod N`: `X_y = { X_x | x² = y }`. -/
def invSqSystem (N : ℕ) [NeZero N] : FlatSystem { x : ZMod N // IsUnit x } :=
  fun y x => x.1 ^ 2 = y.1

theorem mem_invSqSystem {N : ℕ} [NeZero N] (y : { x : ZMod N // IsUnit x })
    (a : Hyperset.{0}) :
    Hyperset.mem a (solveFlat (invSqSystem N) y)
      ↔ ∃ x : { x : ZMod N // IsUnit x }, x.1 ^ 2 = y.1 ∧ a = solveFlat (invSqSystem N) x :=
  mem_solveFlat _ _ _

/-- The inverse-squaring graph rooted at a unit `x` of `ZMod N`. -/
def unitGraph (N : ℕ) [NeZero N] (x : { x : ZMod N // IsUnit x }) :
    PointedGraph.{0} :=
  { V := { x : ZMod N // IsUnit x }, root := x, edge := invSqSystem N }

/-- The unit `1` of `ZMod N`. -/
def oneUnit (N : ℕ) [NeZero N] : { x : ZMod N // IsUnit x } := ⟨1, isUnit_one⟩

/-- The unit `-1` of `ZMod N`. -/
def negOneUnit (N : ℕ) [NeZero N] : { x : ZMod N // IsUnit x } :=
  ⟨-1, by
    exact isUnit_iff_exists_inv.mpr ⟨(-1 : ZMod N), by ring⟩⟩

/-- The bridge from AFA separation to factor extraction: a unit involution
`u² ≡ 1 (mod N)` whose inverse-squaring hyperset is separated from the
hypersets of both `1` and `-1` strictly splits `N`. Separation from `1`
forces `u ≠ 1` (the graph of `1` is the squaring fixed point, never
bisimilar to a separated root's graph), separation from `-1` forces
`u ≠ -1` (equal roots give equal graphs), so `u` is a nontrivial square
root of unity and `Nat.gcd (u.val - 1) N` is a nontrivial factor. -/
theorem factor_of_separated_sqrt_one {N : ℕ} (hN : 2 < N) [NeZero N]
    (u : { x : ZMod N // IsUnit x })
    (hu_sq : u.1 ^ 2 = 1)
    (hsep1 : Quotient.mk bisimSetoid (unitGraph N u)
      ≠ Quotient.mk bisimSetoid (unitGraph N (oneUnit N)))
    (hsep2 : Quotient.mk bisimSetoid (unitGraph N u)
      ≠ Quotient.mk bisimSetoid (unitGraph N (negOneUnit N))) :
    1 < Nat.gcd (u.1.val - 1) N ∧ Nat.gcd (u.1.val - 1) N < N := by
  have hltN : u.1.val < N := ZMod.val_lt u.1
  have hu1z : u.1 ≠ 1 := by
    intro he
    refine hsep1 (congrArg (Quotient.mk bisimSetoid) ?_)
    exact congrArg (unitGraph N)
      (Subtype.ext (show u.1 = (oneUnit N).1 from he))
  have huneq : u.1 ≠ -1 := by
    intro he
    refine hsep2 (congrArg (Quotient.mk bisimSetoid) ?_)
    exact congrArg (unitGraph N)
      (Subtype.ext (show u.1 = (negOneUnit N).1 from he))
  have hzN : Fact (1 < N) := ⟨by omega⟩
  have huzero : u.1.val ≠ 0 := by
    intro h0
    have hu0 : u.1 = 0 := (ZMod.val_eq_zero u.1).mp h0
    have hs := hu_sq
    rw [hu0] at hs
    have h01 : (0 : ZMod N) = 1 := by simpa using hs
    exact zero_ne_one h01
  have huval1 : u.1.val ≠ 1 := by
    intro he
    refine hu1z ?_
    rw [← ZMod.natCast_zmod_val u.1, he]
    simp
  have hnegval : (-1 : ZMod N).val = N - 1 := by
    obtain ⟨k, hk⟩ : ∃ k, N = k + 1 := ⟨N - 1, by omega⟩
    subst hk
    simpa using ZMod.val_neg_one k
  have hvalne : u.1.val ≠ N - 1 := by
    intro he
    exact huneq (ZMod.val_injective N (he.trans hnegval.symm))
  have hmod : (u.1.val ^ 2) % N = 1 % N := by
    refine (ZMod.natCast_eq_natCast_iff' _ _ _).mp ?_
    rw [Nat.cast_pow, ZMod.natCast_zmod_val, hu_sq]
    simp
  have hsq : (u.1.val * u.1.val) % N = 1 := by
    rw [← Nat.pow_two, hmod, Nat.mod_eq_of_lt (by omega : (1 : ℕ) < N)]
  exact factor_of_nontrivial_sqrt_one hN (by omega) (by omega) hsq

/-! ## Bridge IV: rho-cycles and ambiguous-form fixed points -/

/-- A rho-reducer on forms read as a flat system over the form space. -/
def rhoSystem {α : Type u} (rho : α → α) : FlatSystem α := fun x y => y = rho x

/-- SQUFOF midpoint interface: a half-period ambiguous hit with
`a ∣ N`, `1 < a < N` exhibits the nontrivial factorization. The cycle-side
obligation, that the half-period involution on the principal rho-cycle of
discriminant `4kN` lands on such a form, is the SQUFOF theorem supplied by
the cycle machinery for concrete fields. -/
theorem split_of_ambiguous_hit {N a : ℕ}
    (ha : 1 < a) (hadvd : a ∣ N) (hlt : a < N) :
    ∃ q : ℕ, 1 < q ∧ q < N ∧ a * q = N :=
  proper_divisor_factorization ha hadvd hlt

end Imscribing.Millennium.AczelAFASemiprime

#print axioms Imscribing.Millennium.AczelAFASemiprime.solveFlat_unique
#print axioms Imscribing.Millennium.AczelAFASemiprime.hyperset_coind
#print axioms Imscribing.Millennium.AczelAFASemiprime.mem_solveFlat
#print axioms Imscribing.Millennium.AczelAFASemiprime.factor_of_nontrivial_idempotent
#print axioms Imscribing.Millennium.AczelAFASemiprime.factor_of_nontrivial_sqrt_one
#print axioms Imscribing.Millennium.AczelAFASemiprime.peirce_mu_comp_delta
#print axioms Imscribing.Millennium.AczelAFASemiprime.selfGraph_bisim_descend
#print axioms Imscribing.Millennium.AczelAFASemiprime.arev_fixed_iff
#print axioms Imscribing.Millennium.AczelAFASemiprime.factor_of_separated_sqrt_one
