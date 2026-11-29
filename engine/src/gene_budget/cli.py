import argparse
import json

from .core.models import EffectiveProblem
from .core.operator import BudgetSolver
from .formal.certificates import make_certificate
from .formal.verifier import verify_monotonicity_grid


def main():
    p=argparse.ArgumentParser(prog="gene-budget"); sub=p.add_subparsers(dest="cmd",required=True)
    t=sub.add_parser("transform"); t.add_argument("--budget",type=float,required=True); t.add_argument("--states",type=int,default=1000)
    sub.add_parser("verify")
    a=p.parse_args()
    if a.cmd=="transform":
        _policy,out,event=BudgetSolver().transform(EffectiveProblem(a.states,.01,10),a.budget); print(event.to_json()); print(json.dumps({"output_states":out.state_count}))
    else: print(json.dumps(make_certificate(verify_monotonicity_grid()),indent=2))
if __name__=="__main__": main()
