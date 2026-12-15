/-!
  ClinkTypes.lean
  Layer 4 (with Layer 2 schema): proximity, tier, dual-pair and face
  types for CLINK output, with decidable Boolean checkers mirroring
  the repaired Python validator rules: dual-pair promoted-atom
  uniqueness, and tier-required glyphs (O_∞ needs 𐑹 𐑫 𐑭 ⊙;
  O₁ needs ⊙ or 𐑮). Pure Lean 4 Init, zero imports beyond Init.
-/

namespace ClinkTypes

inductive Proximity where
  | matchK
  | close
  | distant
  deriving DecidableEq

inductive OuroboricityTier where
  | O0
  | O1
  | O2
  | O2dag
  | Oinf
  | OinfPlus
  deriving DecidableEq

abbrev Shavian49 := Fin 49

/-- One face of a CLINK record: twelve slots in primitive order. -/
structure ClinkFace where
  glyphs : Fin 12 → String
  proximities : Fin 12 → Proximity
  promoted : Fin 12 → Bool
  atoms : Fin 12 → String

/-- The six Frobenius-dual slot pairs. -/
def dualPairs : List (Fin 12 × Fin 12) :=
  [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]

/-- Dual-pair coupling: the two slots of a pair never carry the same
nonempty promoted atom. -/
def dualPairsOk (f : ClinkFace) : Bool :=
  dualPairs.all fun p =>
    !(f.promoted p.1 && f.promoted p.2 &&
      (f.atoms p.1 == f.atoms p.2) && !(f.atoms p.1 == ""))

/-- Slot glyph presence: every slot names a glyph. -/
def glyphsPresent (f : ClinkFace) : Bool :=
  (List.finRange 12).all fun i => !(f.glyphs i == "")

def faceContains (f : ClinkFace) (g : String) : Bool :=
  (List.finRange 12).any fun i => f.glyphs i == g

/-- Tier-required glyphs: O_∞ (and O_∞⁺) require all four; O₁
requires ⊙ or 𐑮; other tiers carry no stated requirement. -/
def tierOk (t : OuroboricityTier) (f : ClinkFace) : Bool :=
  match t with
  | .Oinf =>
      faceContains f "𐑹" && faceContains f "𐑫" &&
      faceContains f "𐑭" && faceContains f "⊙"
  | .OinfPlus =>
      faceContains f "𐑹" && faceContains f "𐑫" &&
      faceContains f "𐑭" && faceContains f "⊙"
  | .O1 => faceContains f "⊙" || faceContains f "𐑮"
  | _ => true

/-- A complete dual record: FP and EP faces with pair coupling. -/
structure Uroboræus where
  fp : ClinkFace
  ep : ClinkFace
  dual_ok : Bool

def uroboræusOk (u : Uroboræus) : Bool :=
  u.dual_ok && dualPairsOk u.fp && dualPairsOk u.ep &&
  glyphsPresent u.fp && glyphsPresent u.ep

/-- The empty face: no glyphs, nothing promoted. -/
def emptyFace : ClinkFace where
  glyphs := fun _ => ""
  proximities := fun _ => .distant
  promoted := fun _ => false
  atoms := fun _ => ""

theorem emptyFace_dualPairsOk : dualPairsOk emptyFace = true := by decide

theorem emptyFace_noGlyphs : glyphsPresent emptyFace = false := by decide

theorem emptyFace_tierOinf_fails : tierOk .Oinf emptyFace = false := by decide

/-- A face carrying the O_∞ required glyphs in slots 0, 1, 2, 8. -/
def tierFace : ClinkFace where
  glyphs := fun i => if i = 0 then "𐑹" else if i = 1 then "𐑫"
    else if i = 2 then "𐑭" else if i = 8 then "⊙" else "x"
  proximities := fun _ => .matchK
  promoted := fun _ => false
  atoms := fun _ => ""

theorem tierFace_tierOinf_ok : tierOk .Oinf tierFace = true := by decide

theorem tierFace_tierO1_ok : tierOk .O1 tierFace = true := by decide

/-- A face whose dual pair (0,1) carries the same promoted atom:
pair coupling fails. -/
def badPairFace : ClinkFace where
  glyphs := fun _ => "x"
  proximities := fun _ => .close
  promoted := fun i => i = 0 || i = 1
  atoms := fun _ => "BRIDGE_EXIST"

theorem badPairFace_fails : dualPairsOk badPairFace = false := by decide

end ClinkTypes
