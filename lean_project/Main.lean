import GeneBudget.ProblemTransformation
import GeneBudget.Hysteresis

def main : IO Unit := do
  IO.println "GENE-BUDGET Lean project OK"

-- Re-export key theorems
#check GeneBudget.irea_monotone
#check GeneBudget.irea_nonneg
#check GeneBudget.distortion_zero_iff
#check GeneBudget.distortion_nonneg
#check GeneBudget.hysteresis_abundant_stable
#check GeneBudget.no_direct_recovery
#check GeneBudget.theta_at_zero
#check GeneBudget.theta_at_full
