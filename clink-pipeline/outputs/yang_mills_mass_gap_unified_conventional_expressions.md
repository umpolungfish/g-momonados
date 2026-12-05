# Unified Conventional Expressions for the Yang–Mills Mass-Gap Catalog

Each section starts from the catalog statement and the exact tuple supplied to both CL8NK (FP) and CL9NK (EP). Its unified expression joins the conventional formulas selected by the two face-indexed outputs, each tagged with its originating face and tuple position.

Because `mathematical_physics` is selected explicitly for this document, every expansion below belongs to that one standalone discipline. The same navigator formulas under a different discipline produce different conventional expressions and Lean statements.

## lattice_scaling

**Catalog statement:** The lattice scaling is four sequences Lₛ,Lₜ:ℕ→ℕ and a,β:ℕ→ℝ, with Lₛ(m),Lₜ(m)→∞, a(m)>0, a(m)→0, β(m)≥0, and β(m)→∞.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑬⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑳⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑬⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑳⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL8NK/FP ≺[𐑬] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑳]

$$
∃a∈A∃b∈B( type(a) ≠ type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑳] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists a in the physical state in A in the physical state, there exists b in the physical state in B in the physical state: (physical type index of a is distinct from physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∃ a : MatPhys.Set, (MatPhys.subS a A) ∧ (∃ b : MatPhys.Set, (MatPhys.subS b B) ∧ ((MatPhys.typeOf a) ≠ (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL9NK/EP ≺[𐑬] (MOAT_PARITY; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑳]

$$
∃a∈A∃b∈B( type(a) ≠ type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑳] (MOAT_BRIDGE_TYPE; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists a in the physical state in A in the physical state, there exists b in the physical state in B in the physical state: (physical type index of a is distinct from physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∃ a : MatPhys.Set, (MatPhys.subS a A) ∧ (∃ b : MatPhys.Set, (MatPhys.subS b B) ∧ ((MatPhys.typeOf a) ≠ (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## lattice_observable

**Catalog statement:** The lattice observable is a family Oₘ(x,U)∈ℂ, indexed by lattice size m, spacetime point x∈ℝ⁴, and SU(N) link configuration U on the corresponding four-dimensional lattice.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## gauge_invariance

**Catalog statement:** The gauge-invariance property is the equation Oₘ(x,g·U)=Oₘ(x,U) for every lattice gauge transformation g.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑛⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑛⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑛]

$$
dim(x) = 0 ∧ fin(x)
$$

Face reading: CL8NK/FP ⊢[𐑛] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 0) and physical finite support of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 0) ∧ (MatPhys.finP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑛]

$$
dim(x) = 0 ∧ fin(x)
$$

Face reading: CL9NK/EP ⊢[𐑛] (PRIME_POINT; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 0) and physical finite support of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 0) ∧ (MatPhys.finP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## nonconstancy

**Catalog statement:** The nonconstancy property is the existence, for every m,x, of two link configurations U₁,U₂ such that Oₘ(x,U₁)≠Oₘ(x,U₂).

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑰⋅𐑾⋅𐑿⋅𐑞⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑖⋅𐑳⋅𐑴⟩
CL9NK: ⟨𐑨⋅𐑰⋅𐑾⋅𐑿⋅𐑞⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑖⋅𐑳⋅𐑴⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑰]

$$
x ⊆ y ∧ cont(y)
$$

Face reading: CL8NK/FP ⊣[𐑰] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical inclusion and physical continuity of y)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.opLE x y) ∧ (MatPhys.contP y))
```

</details>

### E_3: CL8NK/FP ≻[𐑾]

$$
lr⇔(x, y) ∧ Θ(x, y) ∧ ¬ Θ(y, x)
$$

Face reading: CL8NK/FP ≻[𐑾] (LR_DUAL; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical left-right duality of x, y and physical dominance of x, y) and not (physical dominance of y, x))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), (((x = MatPhys.opNeg y) ∧ (MatPhys.opLE x y)) ∧ ¬((MatPhys.opLE y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL8NK/FP ∋[𐑜] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑳]

$$
∃a∈A∃b∈B( type(a) ≠ type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑳] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists a in the physical state in A in the physical state, there exists b in the physical state in B in the physical state: (physical type index of a is distinct from physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∃ a : MatPhys.Set, (MatPhys.subS a A) ∧ (∃ b : MatPhys.Set, (MatPhys.subS b B) ∧ ((MatPhys.typeOf a) ≠ (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑴]

$$
∮_γ A = nπ ∧ n ∈ ℤ₂
$$

Face reading: CL8NK/FP ⊡[𐑴] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical contour integral equals the physical nπ) and (n in the physical state belongs to the physical ℤ₂))
```

```lean
∀ (A : MatPhys.Set) (n : Nat) (γ : Nat), (((MatPhys.contour γ A) = (n * MatPhys.piC)) ∧ (n % 2 = 0))
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑰]

$$
x ⊆ y ∧ cont(y)
$$

Face reading: CL9NK/EP ⊣[𐑰] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical inclusion and physical continuity of y)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.opLE x y) ∧ (MatPhys.contP y))
```

</details>

### E_15: CL9NK/EP ≻[𐑾]

$$
lr⇔(x, y) ∧ Θ(x, y) ∧ ¬ Θ(y, x)
$$

Face reading: CL9NK/EP ≻[𐑾] (LR_DUAL; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical left-right duality of x, y and physical dominance of x, y) and not (physical dominance of y, x))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), (((x = MatPhys.opNeg y) ∧ (MatPhys.opLE x y)) ∧ ¬((MatPhys.opLE y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL9NK/EP ∋[𐑜] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑳]

$$
∃a∈A∃b∈B( type(a) ≠ type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑳] (MOAT_BRIDGE_TYPE; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists a in the physical state in A in the physical state, there exists b in the physical state in B in the physical state: (physical type index of a is distinct from physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∃ a : MatPhys.Set, (MatPhys.subS a A) ∧ (∃ b : MatPhys.Set, (MatPhys.subS b B) ∧ ((MatPhys.typeOf a) ≠ (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑴]

$$
∮_γ A = nπ ∧ n ∈ ℤ₂
$$

Face reading: CL9NK/EP ⊡[𐑴] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical contour integral equals the physical nπ) and (n in the physical state belongs to the physical ℤ₂))
```

```lean
∀ (A : MatPhys.Set) (n : Nat) (γ : Nat), (((MatPhys.contour γ A) = (n * MatPhys.piC)) ∧ (n % 2 = 0))
```

</details>

## continuum_schwinger_functions

**Catalog statement:** The continuum Schwinger functions are functions Sₙ:(ℝ⁴)ⁿ→ℂ, one for every integer n≥0.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## schwinger_convergence

**Catalog statement:** The Schwinger convergence property is, for every n and every x₁,…,xₙ∈ℝ⁴, lim_{m→∞} ⟨∏_{j=1}^{n} O_m(x_j,U)⟩_{L_s(m),L_t(m),β(m)}=S_n(x₁,…,xₙ), where the expectation is taken in the finite-volume SU(N) Wilson lattice measure.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## positive_mass

**Catalog statement:** The positive mass is a real number Δ>0.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑿⋅𐑐⋅𐑧⋅𐑚⋅𐑜⋅⊙⋅𐑖⋅𐑙⋅𐑴⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑿⋅𐑐⋅𐑧⋅𐑚⋅𐑜⋅⊙⋅𐑖⋅𐑙⋅𐑴⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL8NK/FP ∋[𐑜] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑴]

$$
∮_γ A = nπ ∧ n ∈ ℤ₂
$$

Face reading: CL8NK/FP ⊡[𐑴] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical contour integral equals the physical nπ) and (n in the physical state belongs to the physical ℤ₂))
```

```lean
∀ (A : MatPhys.Set) (n : Nat) (γ : Nat), (((MatPhys.contour γ A) = (n * MatPhys.piC)) ∧ (n % 2 = 0))
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL9NK/EP ∋[𐑜] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑴]

$$
∮_γ A = nπ ∧ n ∈ ℤ₂
$$

Face reading: CL9NK/EP ⊡[𐑴] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical contour integral equals the physical nπ) and (n in the physical state belongs to the physical ℤ₂))
```

```lean
∀ (A : MatPhys.Set) (n : Nat) (γ : Nat), (((MatPhys.contour γ A) = (n * MatPhys.piC)) ∧ (n % 2 = 0))
```

</details>

## rotation_invariance

**Catalog statement:** The rotation-invariance property is Sₙ(Rx₁,…,Rxₙ)=Sₙ(x₁,…,xₙ) for every n, every R∈SO(4), and every x₁,…,xₙ.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## permutation_symmetry

**Catalog statement:** The permutation-symmetry property is Sₙ(x_{σ(1)},…,x_{σ(n)})=Sₙ(x₁,…,xₙ) for every permutation σ of the n points.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑛⋅𐑡⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑛⋅𐑡⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑛]

$$
dim(x) = 0 ∧ fin(x)
$$

Face reading: CL8NK/FP ⊢[𐑛] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 0) and physical finite support of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 0) ∧ (MatPhys.finP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑛]

$$
dim(x) = 0 ∧ fin(x)
$$

Face reading: CL9NK/EP ⊢[𐑛] (PRIME_POINT; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 0) and physical finite support of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 0) ∧ (MatPhys.finP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## reflection_positivity

**Catalog statement:** The reflection-positivity property is ∑_{i,j=1}^{r} overline(c_i)c_j S_{p_i+p_j}(θX_i,X_j)≥0 for every finite collection of coefficients cᵢ∈ℂ and positive-time point configurations Xᵢ, where θ(t,x)=(-t,x).

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑽⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑽⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL8NK/FP ≺[𐑬] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL9NK/EP ≺[𐑬] (MOAT_PARITY; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## translation_invariance

**Catalog statement:** \[\forall n\ (a \in \mathbb{R}^4)\ (x : \mathrm{Fin}\,n \to \mathbb{R}^4),\quad S_n(x + a) = S_n(x)\]

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## exponential_clustering

**Catalog statement:** The exponential-clustering property is a bound |Sₙ₊ᵣ(X,Y)-Sₙ(X)Sᵣ(Y)|≤C_{n,r}e^{-Δd(X,Y)} for separated finite point configurations X,Y, with constants C_{n,r} independent of their separation.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL8NK/FP ∋[𐑜] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL9NK/EP ∋[𐑜] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## non_gaussianity

**Catalog statement:** The non-Gaussian property is the existence of four points x₁,x₂,x₃,x₄ for which the fourth connected Schwinger function is nonzero. With μᵢ=S₁(xᵢ) and Cᵢⱼ=S₂(xᵢ,xⱼ)-μᵢμⱼ, at least one quadruple satisfies S₄(x₁,x₂,x₃,x₄)≠C₁₂C₃₄+C₁₃C₂₄+C₁₄C₂₃+μ₁μ₂C₃₄+μ₁μ₃C₂₄+μ₁μ₄C₂₃+μ₂μ₃C₁₄+μ₂μ₄C₁₃+μ₃μ₄C₁₂+μ₁μ₂μ₃μ₄.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑑⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑑⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑜⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL8NK/FP ≺[𐑬] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL8NK/FP ∋[𐑜] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL9NK/EP ≺[𐑬] (MOAT_PARITY; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL9NK/EP ∋[𐑜] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## schwinger_normalization

**Catalog statement:** The Schwinger-function normalization is S₀=1.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑦⋅𐑸⋅𐑑⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑜⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑦⋅𐑸⋅𐑑⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑜⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL8NK/FP ⊢[𐑦] (HOLOGRAPHIC_STATE; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL8NK/FP ∋[𐑜] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL9NK/EP ⊢[𐑦] (HOLOGRAPHIC_STATE; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑜]

$$
f ∨ g ∨ h
$$

Face reading: CL9NK/EP ∋[𐑜] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state or g in the physical state) or h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∨ (MatPhys.liftProp g)) ∨ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## schwinger_function_bound

**Catalog statement:** The Schwinger-function bound is the existence of M≥0 such that |Sₙ(x₁,…,xₙ)|≤Mⁿ for every n and every set of points.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑦⋅𐑸⋅𐑩⋅𐑬⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑦⋅𐑸⋅𐑩⋅𐑬⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL8NK/FP ⊢[𐑦] (HOLOGRAPHIC_STATE; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL8NK/FP ≺[𐑬] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL9NK/EP ⊢[𐑦] (HOLOGRAPHIC_STATE; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL9NK/EP ≺[𐑬] (MOAT_PARITY; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## reflection_kernel_hermiticity

**Catalog statement:** The reflection-kernel Hermiticity property is K(X,Y)=overline(K(Y,X)) for all positive-time configurations X,Y, where K is the inner-product kernel induced by the Schwinger functions.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑬⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑬⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL8NK/FP ≺[𐑬] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑬]

$$
ℤ₂(x) ∧ ¬(x = -x)
$$

Face reading: CL9NK/EP ≺[𐑬] (MOAT_PARITY; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical parity class of x and not ((x in the physical state equals physical -x)))
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.opNeg (MatPhys.opNeg x) = x) ∧ ¬((x = (MatPhys.opNeg x))))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## time_shift_intertwining

**Catalog statement:** The time-shift property is K(TₜX,Y)=K(X,TₜY) for every t≥0 and all positive-time configurations X,Y.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑩⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## os_hilbert_space

**Catalog statement:** The Hilbert-space object is the completion of positive-time configurations modulo the zero-norm vectors, using the inner product induced by K.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑖⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## vacuum_vector

**Catalog statement:** The vacuum object is the vector represented by the empty configuration in that Hilbert space, with norm 1.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑽⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑖⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑽⋅𐑿⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑖⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL8NK/FP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑖]

$$
∃y∃z( y ∈ x ∧ z ∈ y ∧ ¬ z ∈ x ∧ rank(z) < rank(y) )
$$

Face reading: CL9NK/EP ⊥[𐑖] (TEMPD2; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state, there exists z in the physical state: ((((y in the physical state belongs to x in the physical state) and (z in the physical state belongs to y in the physical state)) and not ((z in the physical state belongs to x in the physical state))) and (physical rank of z is less than physical rank of y))
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (∃ z : MatPhys.Set, ((((MatPhys.memb y x) ∧ (MatPhys.memb z y)) ∧ ¬((MatPhys.memb z x))) ∧ ((MatPhys.rank z) < (MatPhys.rank y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## poincare_representation

**Catalog statement:** The Poincaré representation is a map g↦U(g) from the four-dimensional Poincaré group to unitary operators on the Hilbert space, satisfying U(1)=I, U(gh)=U(g)U(h), and strong continuity under translations.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## field_family

**Catalog statement:** The field object is a family of operators ϕ(x) on that Hilbert space, indexed by Minkowski spacetime points x∈ℝ⁴.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑓⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑗⋅𐑞⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑓⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## field_covariance

**Catalog statement:** The field-covariance property is U(g)ϕ(x)U(g)⁻¹=ϕ(gx) for every Poincaré transformation g and every x.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## locality

**Catalog statement:** The locality property is [ϕ(x),ϕ(y)]=0 whenever (x-y)₀²-‖x-y‖²<0.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑡⋅𐑩⋅𐑿⋅𐑐⋅𐑧⋅𐑚⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑚]

$$
∀y∈x( |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑚] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state in x in the physical state: (physical |y| is less than physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, (MatPhys.subS y x) → ((MatPhys.rank y) < (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## vacuum_cyclicity

**Catalog statement:** The vacuum-cyclicity property is density of the linear span of the vacuum and all vectors ϕ(x₁)⋯ϕ(xₖ)Ω in the Hilbert space.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑥⋅𐑩⋅𐑿⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑥⋅𐑩⋅𐑿⋅𐑞⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑥]

$$
cross(x, y) ∧ ¬ meet(x, y)
$$

Face reading: CL8NK/FP ⊣[𐑥] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical crossing of x, y and not (physical meeting of x, y))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.brac x y ≠ MatPhys.scale0) ∧ ¬((MatPhys.brac x y = MatPhys.scale0)))
```

</details>

### E_3: CL8NK/FP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL8NK/FP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL8NK/FP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑥]

$$
cross(x, y) ∧ ¬ meet(x, y)
$$

Face reading: CL9NK/EP ⊣[𐑥] (MOAT_CROSS; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical crossing of x, y and not (physical meeting of x, y))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.brac x y ≠ MatPhys.scale0) ∧ ¬((MatPhys.brac x y = MatPhys.scale0)))
```

</details>

### E_15: CL9NK/EP ≻[𐑩]

$$
x ↑ y ∧ ¬(y ↑ x)
$$

Face reading: CL9NK/EP ≻[𐑩] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical successor relation and not (physical reverse successor))
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set), ((MatPhys.ladder x y) ∧ ¬((MatPhys.ladder y x)))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑞]

$$
Tr(ρ²) < 1 ∧ ρ = Σ p_i |i⟩⟨i|
$$

Face reading: CL9NK/EP ⋈[𐑞] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical Tr of ρ² is less than the physical 1) and (ρ in the physical state equals physical mixture decomposition))
```

```lean
∀ (ρ : MatPhys.Set), (((MatPhys.traceSq ρ) < 1) ∧ (ρ = (MatPhys.mixDecomp ρ)))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## euclidean_time_semigroup

**Catalog statement:** The Euclidean time-evolution semigroup is a family T(t), t≥0, of self-adjoint contractions satisfying T(0)=I, T(s+t)=T(s)T(t), and T(t)Ω=Ω.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑦⋅𐑡⋅𐑽⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑦⋅𐑡⋅𐑽⋅𐑗⋅𐑐⋅𐑧⋅𐑲⋅𐑝⋅⊙⋅𐑓⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL8NK/FP ⊢[𐑦] (HOLOGRAPHIC_STATE; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL8NK/FP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL8NK/FP ∈[𐑲] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑦]

$$
V = L(x) ∧ selfmodel(x) ∧ x ∈ V
$$

Face reading: CL9NK/EP ⊢[𐑦] (HOLOGRAPHIC_STATE; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((V in the physical state equals physical L of x) and physical self-model of x) and (x in the physical state belongs to V in the physical state))
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.Univ = x) ∧ (MatPhys.selfmodel x)) ∧ (MatPhys.selfmodel x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑡]

$$
graph(x) ∧ branch(x)
$$

Face reading: CL9NK/EP ⊣[𐑡] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical incidence graph of x and physical branch locus of x)
```

```lean
∀ (x : MatPhys.Set), ((MatPhys.graphP x) ∧ (MatPhys.branchP x))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑲]

$$
∀y( y ⊂ x → |y| < |x| )
$$

Face reading: CL9NK/EP ∈[𐑲] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every y in the physical state: ((y in the physical state is properly contained in x in the physical state) implies (physical |y| is less than physical |x|))
```

```lean
∀ (x : MatPhys.Set), (∀ y : MatPhys.Set, ((MatPhys.opLE y x) → ((MatPhys.rank y) < (MatPhys.rank x))))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## semigroup_mass_gap

**Catalog statement:** The semigroup mass-gap property is ‖T(t)v‖≤e^{-Δt}‖v‖ for every t≥0 and every vector v orthogonal to the vacuum.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑽⋅𐑿⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑒⋅𐑙⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL8NK/FP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_4: CL8NK/FP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL8NK/FP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL8NK/FP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL8NK/FP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑽]

$$
f ⊣ g ∧ L Adj(f, g)
$$

Face reading: CL9NK/EP ≻[𐑽] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical adjunction and physical adjunction of f, g)
```

```lean
∀ (f : Prop) (g : Prop), ((MatPhys.adjP f g) ∧ (MatPhys.adjP f g))
```

</details>

### E_16: CL9NK/EP ≺[𐑿]

$$
|ψ⟩ = Σ c_i |e_i⟩
$$

Face reading: CL9NK/EP ≺[𐑿] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(the physical |ψ⟩ equals physical spectral decomposition)
```

```lean
∀ (ψ : MatPhys.Set), (ψ = (MatPhys.supDecomp ψ))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑒]

$$
∃y( P(y) ↔ P(S²(y)) )
$$

Face reading: CL9NK/EP ⊥[𐑒] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state: (physical projector of y iff physical projector of S²(y))
```

```lean
(∃ y : MatPhys.Set, ((MatPhys.proj y) ↔ (MatPhys.proj (MatPhys.sact (MatPhys.sact y)))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑙]

$$
|A| = 1 ∧ |B| = 1
$$

Face reading: CL9NK/EP ⊞[𐑙] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical |A| equals the physical 1) and (physical |B| equals the physical 1))
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (((MatPhys.rank A) = 1) ∧ ((MatPhys.rank B) = 1))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

## continuum_yang_mills_mass_gap_witness

**Catalog statement:** The final continuum Yang–Mills object is the single Schwinger-function family Sₙ arising as the stated limit of the SU(N) Wilson lattice expectations and satisfying all the listed Euclidean properties, with Δ>0 and the reconstructed Hilbert-space objects and properties above.

**Tuple supplied to both faces:** `CL8NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩
CL9NK: ⟨𐑨⋅𐑸⋅𐑑⋅𐑗⋅𐑐⋅𐑧⋅𐑔⋅𐑝⋅⊙⋅𐑓⋅𐑕⋅𐑷⟩`

**Unified conventional expression:**

```text
E_1 and E_2 and E_3 and E_4 and E_5 and E_6 and E_7 and E_8 and E_9 and E_10 and E_11 and E_12 and E_13 and E_14 and E_15 and E_16 and E_17 and E_18 and E_19 and E_20 and E_21 and E_22 and E_23 and E_24
```

### E_1: CL8NK/FP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL8NK/FP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_2: CL8NK/FP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL8NK/FP ⊣[𐑸] (HOLOBOUND; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_3: CL8NK/FP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL8NK/FP ≻[𐑑] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_4: CL8NK/FP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL8NK/FP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_5: CL8NK/FP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL8NK/FP ⋈[𐑐] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_6: CL8NK/FP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL8NK/FP ⊤[𐑧] (unpromoted; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_7: CL8NK/FP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL8NK/FP ∈[𐑔] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_8: CL8NK/FP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL8NK/FP ∋[𐑝] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_9: CL8NK/FP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL8NK/FP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_10: CL8NK/FP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL8NK/FP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_11: CL8NK/FP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL8NK/FP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_12: CL8NK/FP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL8NK/FP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

### E_13: CL9NK/EP ⊢[𐑨]

$$
dim(x) = 2 ∧ sur(x)
$$

Face reading: CL9NK/EP ⊢[𐑨] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical dimension of x equals the physical 2) and physical surjectivity of x)
```

```lean
∀ (x : MatPhys.Set), (((MatPhys.rank x) = 2) ∧ (MatPhys.surP x))
```

</details>

### E_14: CL9NK/EP ⊣[𐑸]

$$
bound_⊙(a, f) ∧ Refl(a, f) ∧ holo(x, a)
$$

Face reading: CL9NK/EP ⊣[𐑸] (HOLOBOUND; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical bound of a, f and physical reflexivity of a, f) and physical holographic embedding of x, a)
```

```lean
∀ (a : MatPhys.Set) (f : MatPhys.Set) (x : MatPhys.Set), (((MatPhys.bnd a f) ∧ (MatPhys.reflP a f)) ∧ (MatPhys.holoP x a))
```

</details>

### E_15: CL9NK/EP ≻[𐑑]

$$
Fun(x, y) ∧ Nat(y, z) → Fun(x, z)
$$

Face reading: CL9NK/EP ≻[𐑑] (BRIDGE_COMP; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((physical function space of x, y and physical natural register of y, z) implies physical function space of x, z)
```

```lean
∀ (x : MatPhys.Set) (y : MatPhys.Set) (z : MatPhys.Set), (((MatPhys.opLE x y) ∧ (MatPhys.natP y z)) → (MatPhys.opLE x z))
```

</details>

### E_16: CL9NK/EP ≺[𐑗]

$$
¬∃sym(x)
$$

Face reading: CL9NK/EP ≺[𐑗] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
not (there exists physical symmetry of x: physical symmetry of x)
```

```lean
¬((∃ zq : MatPhys.Set, (MatPhys.symP zq)))
```

</details>

### E_17: CL9NK/EP ⋈[𐑐]

$$
ℏ(x) ∧ [x, p] = iℏ
$$

Face reading: CL9NK/EP ⋈[𐑐] (BRIDGE_COMM; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical quantum of action of x and (physical [x, p] equals the physical iℏ))
```

```lean
∀ (p : Nat) (x : MatPhys.Set), ((0 < MatPhys.card x) ∧ ((MatPhys.brac x (MatPhys.pt p)) = MatPhys.ihbarOp))
```

</details>

### E_18: CL9NK/EP ⊤[𐑧]

$$
τ ≫ T ∧ eq(x) ∧ gate_open(x)
$$

Face reading: CL9NK/EP ⊤[𐑧] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(((τ in the physical state greatly exceeds T in the physical state) and physical identity of x) and physical open gate of x)
```

```lean
∀ (T : Nat) (x : MatPhys.Set) (τ : Nat), (((MatPhys.muchgt τ T) ∧ (x = x)) ∧ (0 < MatPhys.card x))
```

</details>

### E_19: CL9NK/EP ∈[𐑔]

$$
∃y∈x( |y| ∼ |x| )
$$

Face reading: CL9NK/EP ∈[𐑔] (BRIDGE_EXIST; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
there exists y in the physical state in x in the physical state: (physical |y| is equivalent to physical |x|)
```

```lean
∀ (x : MatPhys.Set), (∃ y : MatPhys.Set, (MatPhys.subS y x) ∧ (MatPhys.sim (MatPhys.rank y) (MatPhys.rank x)))
```

</details>

### E_20: CL9NK/EP ∋[𐑝]

$$
f ∧ g ∧ h
$$

Face reading: CL9NK/EP ∋[𐑝] (STITCH_3; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((f in the physical state and g in the physical state) and h in the physical state)
```

```lean
∀ (f : Prop) (g : Prop) (h : Prop), (((MatPhys.liftProp f) ∧ (MatPhys.liftProp g)) ∧ (MatPhys.liftProp h))
```

</details>

### E_21: CL9NK/EP ⊙[⊙]

$$
ξ → ∞ ∧ μ∘δ = id
$$

Face reading: CL9NK/EP ⊙[⊙] (PHI_C; match).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
((ξ in the physical state tends to the physical ∞) and (the physical μ∘δ equals the physical id))
```

```lean
∀ (ξ : Nat), ((MatPhys.limitInf ξ) ∧ (MatPhys.norm = (fun t => t)))
```

</details>

### E_22: CL9NK/EP ⊥[𐑓]

$$
∀x( P(x) ↔ P(S(x)) )
$$

Face reading: CL9NK/EP ⊥[𐑓] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every x in the physical state: (physical projector of x iff physical projector of S(x))
```

```lean
(∀ x : MatPhys.Set, ((MatPhys.proj x) ↔ (MatPhys.proj (MatPhys.sact x))))
```

</details>

### E_23: CL9NK/EP ⊞[𐑕]

$$
∀a∈A∀b∈B( type(a) = type(b) )
$$

Face reading: CL9NK/EP ⊞[𐑕] (unpromoted; close).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
for every a in the physical state in A in the physical state, for every b in the physical state in B in the physical state: (physical type index of a equals physical type index of b)
```

```lean
∀ (A : MatPhys.Set) (B : MatPhys.Set), (∀ a : MatPhys.Set, (MatPhys.subS a A) → (∀ b : MatPhys.Set, (MatPhys.subS b B) → ((MatPhys.typeOf a) = (MatPhys.typeOf b))))
```

</details>

### E_24: CL9NK/EP ⊡[𐑷]

$$
∮_γ dx = 0
$$

Face reading: CL9NK/EP ⊡[𐑷] (unpromoted; distant).

<details>
<summary>Exact mathematical_physics conventional expression and Lean statement</summary>

```text
(physical contour differential equals the physical 0)
```

```lean
∀ (γ : Nat), ((MatPhys.contour γ MatPhys.dxi) = 0)
```

</details>

