from gene_budget.core.monitor import ComputeQuota, SyntheticBattery
from gene_budget.edge import EdgeController, compress_vector, prune_ranked


def test_pruning_compression():
    assert prune_ranked([1,3,2],2)==[1,3]
    assert compress_vector([1,3,5,7],2)==(2,6)

def test_controller_injects_policy():
    c=EdgeController(SyntheticBattery(.5))
    @c.adapt_search
    def f(*,budget_policy): return budget_policy.max_branches
    assert f()>=1 and len(c.events)==1

def test_quota():
    q=ComputeQuota(5,10); assert q.read()==.5; q.consume(3); assert q.read()==.2
