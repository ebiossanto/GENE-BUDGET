from gene_budget.bio import BioSimulator,ToggleSwitch
sim=BioSimulator(ToggleSwitch(),[1,.75,.5,.3,.15])
report=sim.run_stress_sweep([(0.1,4),(4,.1),(1,1)],t_end=30,dt=.02)
print(report)
