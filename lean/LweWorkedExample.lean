namespace LweWorkedExample

def q : Int := 3329

def cmod (x : Int) : Int :=
  let r := Int.emod x q
  if q / 2 < r then r - q else r

def dot : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dot xs ys
  | _, _ => 0

def aRows : List (List Int) :=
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
    [2263, 1709, 2521, 2098,  350, 1398, 2335, 1766, 3102, 1359,  154,  123],
    [1993, 3217, 1869, 1926,  892, 1699, 2491, 2598, 2743, 2986, 1281, 2254],
    [1403, 1993, 3217, 1869,  731,  892, 1699, 2491, 1075, 2743, 2986, 1281],
    [1460, 1403, 1993, 3217,  838,  731,  892, 1699, 2048, 1075, 2743, 2986],
    [ 112, 1460, 1403, 1993, 1630,  838,  731,  892,  343, 2048, 1075, 2743] ]

def bVec : List Int :=
  [98, 308, 2293, 248, 3181, 273, 464, 1987, 791, 243, 369, 1793, 3087, 1241, 221, 1469]

def sTrue : List Int := [1, -1, 0, 1, 0, 1, 1, -1, -1, 0, 1, 1]
def eTrue : List Int := [1, 0, -1, 1, -2, 1, 0, -1, 0, 1, 2, -1, 1, -1, 0, 1]

def crystalStrides : List Nat :=
  [4320000, 864000, 216000, 43200, 14400, 2880, 960, 240, 48, 12, 4, 1]

def encodeCrystal : List Nat → List Nat → Nat
  | c :: cs, s :: ss => c * s + encodeCrystal cs ss
  | _, _ => 0

def sTrueCoords : List Nat := [2, 0, 1, 2, 1, 2, 2, 0, 0, 1, 2, 2]

theorem sTrue_crystal_addr : encodeCrystal sTrueCoords crystalStrides = 8964502 := rfl

def residuals : List (List Int) → List Int → List Int → List Int
  | row :: rs, bi :: bs, s => cmod (bi - dot row s) :: residuals rs bs s
  | _, _, _ => []

theorem witness_ffuse_return : residuals aRows bVec sTrue = eTrue := rfl

/-! Comparison: R_ZFC Boolean Filter vs SIXTEEN_3 Crowley Containment -/

def absInt (x : Int) : Int := if x < 0 then -x else x

def zfcAccepts (rows : List (List Int)) (bs s : List Int) (beta : Int) : Bool :=
  (residuals rows bs s).all (fun r => decide (absInt r ≤ beta))

structure State16 where
  n : Bool
  f : Bool
  t : Bool
  b : Bool
  deriving DecidableEq, Repr

def topT : State16 := ⟨false, false, true, true⟩
def onlyT : State16 := ⟨false, false, true, false⟩
def onlyF : State16 := ⟨false, true, false, false⟩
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

theorem zfc_rejects_true_witness : zfcAccepts aRows bVec sTrue 1 = false := rfl

theorem sixteen3_recovers_crowley_witness :
    let res := evalSixteen3 aRows bVec sTrue 1
    res = crowleyB ∧ res.t = true ∧ res.f = true ∧ truthSwap (truthSwap res) = res :=
  ⟨rfl, rfl, rfl, rfl⟩

end LweWorkedExample
