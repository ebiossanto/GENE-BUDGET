-- GENE-BUDGET: Histerese após restauração de energia.

namespace GeneBudget

inductive Regime where
  | abundant
  | intermediate
  | stress
  | critical
  deriving Repr, DecidableEq

def hysteresis (prev current : Regime) : Regime :=
  match prev, current with
  | Regime.critical, Regime.abundant => Regime.stress
  | Regime.stress, Regime.abundant => Regime.intermediate
  | _, c => c

-- Lema: histerese em abundante-abundante é abundante.
theorem hysteresis_abundant_stable :
    hysteresis Regime.abundant Regime.abundant = Regime.abundant := by
  simp [hysteresis]

-- Lema: histerese de crítico para abundante não é abundante.
theorem no_direct_recovery :
    hysteresis Regime.critical Regime.abundant ≠ Regime.abundant := by
  simp [hysteresis]

-- Limiar adaptativo discretizado.
def theta (B theta0 alpha : Nat) : Nat :=
  theta0 + alpha * (100 - B) / 100

-- Lema: theta com B=0 é theta0 + alpha (máximo).
theorem theta_at_zero (theta0 alpha : Nat) :
    theta 0 theta0 alpha = theta0 + alpha := by
  unfold theta
  simp

-- Lema: theta com B=100 é theta0 (mínimo).
theorem theta_at_full (theta0 alpha : Nat) :
    theta 100 theta0 alpha = theta0 := by
  unfold theta
  simp

end GeneBudget
