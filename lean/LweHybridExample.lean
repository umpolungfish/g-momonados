/-!
  LweHybridExample.lean
  Pure Lean 4 (Init-only, zero imports, zero sorrys).
  Formalizes a complete Hybrid Dual-BKZ + SIXTEEN_3 Crowley + FFUSE witness
  over R_q = Z_3329[X]/(X^4 + 1) with d = 16 (d1 = 4 dual-annihilated + d2 = 12 enum).
-/

namespace LweHybridExample

def q : Int := 3329

def modQ (x : Int) : Int := Int.emod x q

def cmod (x : Int) : Int :=
  let r := Int.emod x q
  if q / 2 < r then r - q else r

def dot : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dot xs ys
  | _, _ => 0

/-- Fuel-bounded transpose: structural on the fuel (length of the first
row), so the equation compiler accepts it and concrete matrices still
compute by definitional unfolding. -/
def transposeAux : Nat → List (List Int) → List (List Int)
  | 0, _ => []
  | _ + 1, [] => []
  | _ + 1, [] :: _ => []
  | n + 1, rows =>
      (rows.map (fun r => r.headD 0)) :: transposeAux n (rows.map (fun r => r.tailD []))

def transpose (rows : List (List Int)) : List (List Int) :=
  transposeAux (rows.headD []).length rows

def matMulMod (A B : List (List Int)) : List (List Int) :=
  let Bt := transpose B
  A.map (fun row => Bt.map (fun col => modQ (dot row col)))

def matVecMod (A : List (List Int)) (v : List Int) : List Int :=
  A.map (fun row => modQ (dot row v))

/-- BKZ-eliminated submatrix A1 (12 x 4 = 3 negacyclic blocks over Z_3329[X]/(X^4+1)). -/
def a1Rows : List (List Int) :=
  [ [2829, 3058,  529, 1629],
    [1700, 2829, 3058,  529],
    [2800, 1700, 2829, 3058],
    [ 271, 2800, 1700, 2829],
    [ 771, 1029,  129,  429],
    [2900,  771, 1029,  129],
    [3200, 2900,  771, 1029],
    [2300, 3200, 2900,  771],
    [2129, 2058, 2029,  400],
    [2929, 2129, 2058, 2029],
    [1300, 2929, 2129, 2058],
    [1271, 1300, 2929, 2129] ]

/-- GPU-enumerated submatrix A2 (12 x 12 = 3 negacyclic blocks). -/
def a2Rows : List (List Int) :=
  [ [3017, 2055, 2156, 1295,  322,  122, 1818, 1332, 1070, 2207, 2284, 2676],
    [2034, 3017, 2055, 2156, 1997,  322,  122, 1818,  653, 1070, 2207, 2284],
    [1173, 2034, 3017, 2055, 1511, 1997,  322,  122, 1045,  653, 1070, 2207],
    [1274, 1173, 2034, 3017, 3207, 1511, 1997,  322, 1122, 1045,  653, 1070],
    [1155, 1533, 1936, 1437, 1648, 1895, 3160,  879, 3149, 2777, 1288, 3138],
    [1892, 1155, 1533, 1936, 2450, 1648, 1895, 3160,  191, 3149, 2777, 1288],
    [1393, 1892, 1155, 1533,  169, 2450, 1648, 1895, 2041,  191, 3149, 2777],
    [1796, 1393, 1892, 1155, 1434,  169, 2450, 1648,  552, 2041,  191, 3149],
    [2098, 1066, 1620,  808, 1766, 2979, 1931,  994,  123,  227, 1970, 3175],
    [2521, 2098, 1066, 1620, 2335, 1766, 2979, 1931,  154,  123,  227, 1970],
    [1709, 2521, 2098, 1066, 1398, 2335, 1766, 2979, 1359,  154,  123,  227],
    [2263, 1709, 2521, 2098,  350, 1398, 2335, 1766, 3102, 1359,  154,  123] ]

/-- Dual BKZ matrix Y (8 x 12) annihilating A1 over Z_3329. -/
def yRows : List (List Int) :=
  [ [ 2,  0,  1,  0, -1,  0,  0,  1,  0,  0,  0,  0],
    [ 0,  2,  0,  1, -1, -1,  0,  0,  0,  0,  0,  0],
    [-1,  0,  2,  0,  0, -1, -1,  0,  0,  0,  0,  0],
    [ 0, -1,  0,  2,  0,  0, -1, -1,  0,  0,  0,  0],
    [ 0,  0,  0,  0,  1, -1,  0, -1, -2,  0, -1,  0],
    [ 0,  0,  0,  0,  1,  1, -1,  0,  0, -2,  0, -1],
    [ 0,  0,  0,  0,  0,  1,  1, -1,  1,  0, -2,  0],
    [ 0,  0,  0,  0,  1,  0,  1,  1,  0,  1,  0, -2] ]

def zero8x4 : List (List Int) :=
  List.replicate 8 (List.replicate 4 (0 : Int))

/-- Exact dual annihilation: Y * A1 ≡ 0 (mod 3329), decoupling s_red from GPU sweep. -/
theorem dual_annihilates_a1 : matMulMod yRows a1Rows = zero8x4 := rfl

def bHybridVec : List Int :=
  [698, 2808, 1993, 1648, 923, 2273, 593, 2158, 1291, 3143, 1598, 2264]

def sRedTrue  : List Int := [1, 0, -1, 1]
def sEnumTrue : List Int := [1, -1, 0, 1, 0, 1, 1, -1, -1, 0, 1, 1]
def eTrue12   : List Int := [1, 0, -1, 1, -2, 1, 0, -1, 0, 1, 2, -1]

def crystalStrides : List Nat :=
  [4320000, 864000, 216000, 43200, 14400, 2880, 960, 240, 48, 12, 4, 1]

def encodeCrystal : List Nat → List Nat → Nat
  | c :: cs, s :: ss => c * s + encodeCrystal cs ss
  | _, _ => 0

def sEnumCoords : List Nat := [2, 0, 1, 2, 1, 2, 2, 0, 0, 1, 2, 2]

theorem sEnum_crystal_addr : encodeCrystal sEnumCoords crystalStrides = 8964502 := rfl

def aProjRows : List (List Int) := matMulMod yRows a2Rows
def bProjVec  : List Int := matVecMod yRows bHybridVec

def residuals (rows : List (List Int)) (bs s : List Int) : List Int :=
  match rows, bs with
  | row :: rs, bi :: bRest => cmod (bi - dot row s) :: residuals rs bRest s
  | _, _ => []

/-- Projected residual on sEnumTrue equals Y * eTrue12, exhibiting spikes -4, 3, -4. -/
theorem projected_residuals_match :
    residuals aProjRows bProjVec sEnumTrue = [2, 2, -4, 3, -4, -2, -2, 0] := rfl

/-! Comparison on the BKZ-projected equations: R_ZFC Boolean Filter vs SIXTEEN_3 -/

def absInt (x : Int) : Int := if x < 0 then -x else x

def zfcAccepts (rows : List (List Int)) (bs s : List Int) (beta : Int) : Bool :=
  (residuals rows bs s).all (fun r => decide (absInt r ≤ beta))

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

def evalRow (r beta : Int) : State16 :=
  let ar := absInt r
  if ar ≤ beta then onlyT
  else if ar ≤ 2 * beta then crowleyB
  else onlyF

def evalSixteen3 (rows : List (List Int)) (bs s : List Int) (beta : Int) : State16 :=
  (residuals rows bs s).foldl (fun acc r => meetT acc (evalRow r beta)) topT

/-- Classical Boolean filter at nominal BKZ bound beta_nom = 2 rejects sEnumTrue. -/
theorem zfc_hybrid_rejects : zfcAccepts aProjRows bProjVec sEnumTrue 2 = false := rfl

/-- SIXTEEN_3 preserves sEnumTrue in Crowley {T, F} across all 8 BKZ-projected rows. -/
theorem sixteen3_hybrid_recovers :
    let res := evalSixteen3 aProjRows bProjVec sEnumTrue 2
    res = crowleyB ∧ res.t = true ∧ res.f = true ∧ truthSwap (truthSwap res) = res :=
  ⟨rfl, rfl, rfl, rfl⟩

/-- FFUSE (μ ∘ δ = id): back-substituting sRedTrue + sEnumTrue recovers eTrue12 identically. -/
def ffuseResiduals (A1 A2 : List (List Int)) (bs s1 s2 : List Int) : List Int :=
  match A1, A2, bs with
  | r1 :: rs1, r2 :: rs2, bi :: bRest =>
      cmod (bi - (dot r1 s1 + dot r2 s2)) :: ffuseResiduals rs1 rs2 bRest s1 s2
  | _, _, _ => []

theorem ffuse_full_recovery :
    ffuseResiduals a1Rows a2Rows bHybridVec sRedTrue sEnumTrue = eTrue12 := rfl

end LweHybridExample
