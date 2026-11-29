from gene_budget.bio import BioSimulator, Repressilator, ToggleSwitch
from gene_budget.bio.simulator import integrate


def test_toggle_nonnegative():
    y=integrate(ToggleSwitch(),(0.1,3.0),.5,t_end=2,dt=.01); assert len(y)==2 and min(y)>=0

def test_repressilator_dimension():
    assert len(integrate(Repressilator(),(1,2,3),.8,t_end=1,dt=.01))==3

def test_sweep():
    r=BioSimulator(ToggleSwitch(),[1,.5,.2]).run_stress_sweep([(0.1,4),(4,.1),(1,1)],t_end=5,dt=.02)
    assert set(r.attractors)=={1,.5,.2} and all(0<=x<=1 for x in r.irea.values())
