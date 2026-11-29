-- GENE-BUDGET: Formalização de transformação de problema.

namespace GeneBudget

-- Espaço acessível como função do orçamento energético B (discretizado 0..4).
def accessibleSpace (B : Nat) : Nat :=
  match B with
  | 0 => 1000
  | 1 => 800
  | 2 => 500
  | 3 => 200
  | _ => 50

-- IREA discretizado (permil), assumindo aH normalizado.
def irea (aB : Nat) : Nat :=
  1000 - aB

theorem irea_le_1000 (aB : Nat) (hB : aB ≤ 1000) :
    irea aB ≤ 1000 := by
  unfold irea
  omega

-- IREA monotonicidade: se aB1 <= aB2 então irea aB1 >= irea aB2.
theorem irea_monotone (aB1 aB2 : Nat) (h : aB1 ≤ aB2) (h1 : aB1 ≤ 1000) (h2 : aB2 ≤ 1000) :
    irea aB2 ≤ irea aB1 := by
  unfold irea
  omega

-- IREA não-negativo.
theorem irea_nonneg (aB : Nat) (h : aB ≤ 1000) :
    irea aB ≥ 0 := by
  unfold irea
  omega

-- Distorção: soma ponderada de diferenças.
def distortion (dS dV dU deps wS wV wU we : Nat) : Nat :=
  wS * dS + wV * dV + wU * dU + we * deps

-- Distorção: se dS=0, dV=0, dU=0, deps=0 então distorção=0.
theorem distortion_zero_iff (wS wV wU we : Nat) :
    distortion 0 0 0 0 wS wV wU we = 0 := by
  unfold distortion
  simp

-- Lema: distorção é não-negativa.
theorem distortion_nonneg (dS dV dU deps wS wV wU we : Nat) :
    distortion dS dV dU deps wS wV wU we ≥ 0 := by
  unfold distortion
  omega

end GeneBudget
