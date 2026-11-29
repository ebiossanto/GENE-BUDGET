from gene_budget.core.monitor import SyntheticBattery
from gene_budget.edge import EdgeController
controller=EdgeController(SyntheticBattery(level=.35))
@controller.adapt_search
def planner(*,budget_policy):
    return {"beam":budget_policy.max_branches,"tau":budget_policy.confidence_tau}
print(planner())
