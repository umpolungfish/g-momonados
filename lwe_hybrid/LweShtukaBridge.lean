import Init.Paraconsistent
import LweHybridVerifier

/-!
  LweShtukaBridge.lean
  Formal bridge between LweHybridVerifier's local State16 register and
  the native Lean.Sixteen3 carrier used by
  Imscribing.AbsoluteShtuka.P4raShtukaCarrier (p4rakernel).

  Build (p4rakernel toolchain, Lean 4.28 + custom Init):
    ~/.elan/toolchains/p4rakernel/bin/lean -o lwe_hybrid/p4ra/LweHybridVerifier.olean \
      lwe_hybrid/LweHybridVerifier.lean
    LEAN_PATH=lwe_hybrid/p4ra ~/.elan/toolchains/p4rakernel/bin/lean \
      lwe_hybrid/LweShtukaBridge.lean

  What is proved here:
    * phi maps the verifier row states to the carrier masks:
      onlyT -> 2 (T), onlyF -> 4 (F), crowleyB -> 6 (GLUT, Ops 10/19/29),
      tier2B -> 7 (N|T|F), topT -> 10 (T|B).
    * phi preserves meetT on the row-evaluation states (In3 and tier2B):
      phi (meetT x y) = Lean.Sixteen3.meet_t (phi x) (phi y).
    * The GLUT hold (join_i with mask 6, the carrier shtukaGlutHold
      operation without the reentry keyword) sends phi onlyT and
      phi crowleyB to mask 6, and phi tier2B to mask 7.
    * The carrier polarity split delta16/mu16 (mirrored verbatim from
      P4raShtukaCarrier.lean lines 46-60) satisfies mu16 (delta16 x) = x.

  What is NOT claimed: LWE FSPLIT (coordinate split of the secret) is
  not delta16 (polarity split of one register). They are two different
  sections with the same retraction shape. No theorem here identifies
  them as functions.
-/

namespace LweShtukaBridge

open LweHybridVerifier

/-- The register map: verifier fields (n, f, t, b) to native
`Lean.Sixteen3.ofBelnap` arguments (hasN, hasT, hasF, hasB). -/
def phi (s : State16) : Lean.Sixteen3 :=
  Lean.Sixteen3.ofBelnap s.n s.t s.f s.b

theorem phi_onlyT : phi onlyT = Lean.Sixteen3.ofMask 2 := by decide

theorem phi_onlyF : phi onlyF = Lean.Sixteen3.ofMask 4 := by decide

theorem phi_crowleyB : phi crowleyB = Lean.Sixteen3.ofMask 6 := by decide

theorem phi_tier2B : phi tier2B = Lean.Sixteen3.ofMask 7 := by decide

theorem phi_topT : phi topT = Lean.Sixteen3.ofMask 10 := by decide

/-- phi preserves the truth meet on row-evaluation states. -/
theorem phi_meetT_in3 (x y : State16) (hx : In3 x) (hy : In3 y) :
    phi (meetT x y) = Lean.Sixteen3.meet_t (phi x) (phi y) := by
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;> decide

/-- phi preserves the truth meet when one side is the tier-2 state. -/
theorem phi_meetT_tier2_left (x : State16) (hx : In3 x) :
    phi (meetT tier2B x) = Lean.Sixteen3.meet_t (phi tier2B) (phi x) := by
  rcases hx with rfl | rfl | rfl <;> decide

theorem phi_meetT_tier2_right (x : State16) (hx : In3 x) :
    phi (meetT x tier2B) = Lean.Sixteen3.meet_t (phi x) (phi tier2B) := by
  rcases hx with rfl | rfl | rfl <;> decide

/-- The GLUT hold: information join with mask 6, as in the carrier's
`shtukaGlutHold` (there stated as a reentry fixed point). -/
def holdGLUT (f : Lean.Sixteen3) : Lean.Sixteen3 :=
  Lean.Sixteen3.join_i f (Lean.Sixteen3.ofMask 6)

theorem holdGLUT_phi_onlyT : holdGLUT (phi onlyT) = Lean.Sixteen3.ofMask 6 := by
  decide

theorem holdGLUT_phi_crowleyB : holdGLUT (phi crowleyB) = Lean.Sixteen3.ofMask 6 := by
  decide

theorem holdGLUT_phi_tier2B : holdGLUT (phi tier2B) = Lean.Sixteen3.ofMask 7 := by
  decide

/-- Carrier polarity twist, mirrored from P4raShtukaCarrier.lean. -/
def frobTwist16 (x : Lean.Sixteen3) : Lean.Sixteen3 :=
  Lean.Sixteen3.ofBelnap x.hasN x.hasF x.hasT x.hasB

def delta16 (x : Lean.Sixteen3) : Lean.Sixteen3 × Lean.Sixteen3 :=
  (Lean.Sixteen3.ofBelnap false x.hasT false x.hasB,
   frobTwist16 (Lean.Sixteen3.ofBelnap x.hasN false x.hasF false))

def mu16 (p : Lean.Sixteen3 × Lean.Sixteen3) : Lean.Sixteen3 :=
  let a := p.1
  let b := frobTwist16 p.2
  Lean.Sixteen3.ofBelnap b.hasN a.hasT b.hasF a.hasB

theorem mu16_comp_delta16 (x : Lean.Sixteen3) : mu16 (delta16 x) = x := by
  cases x with
  | mk hN hT hF hB => rfl

end LweShtukaBridge
