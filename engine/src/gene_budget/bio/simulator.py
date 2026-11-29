from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from .circuits import Circuit


def _rk4_step(c,t,y,dt,b):
    add=lambda a,k,s: tuple(ai+s*ki for ai,ki in zip(a,k))
    k1=c.derivative(t,y,b); k2=c.derivative(t+dt/2,add(y,k1,dt/2),b); k3=c.derivative(t+dt/2,add(y,k2,dt/2),b); k4=c.derivative(t+dt,add(y,k3,dt),b)
    return tuple(max(0.0, yi+dt*(a+2*bb+2*cc+d)/6) for yi,a,bb,cc,d in zip(y,k1,k2,k3,k4))
def integrate(circuit:Circuit,initial:Sequence[float],energy:float,t_end:float=50,dt:float=.02):
    if len(initial)!=circuit.dimension or t_end<=0 or dt<=0 or dt>t_end: raise ValueError("invalid integration arguments")
    y=tuple(float(v) for v in initial); t=0.0
    for _ in range(round(t_end/dt)): y=_rk4_step(circuit,t,y,dt,energy); t+=dt
    return y
def _cluster(points,tol):
    centers=[]
    for p in points:
        for i,c in enumerate(centers):
            if sum((a-b)**2 for a,b in zip(p,c))**.5<=tol:
                centers[i]=tuple((a+b)/2 for a,b in zip(p,c)); break
        else: centers.append(p)
    return tuple(centers)
@dataclass(frozen=True)
class SweepReport:
    attractors:dict[float,tuple[tuple[float,...],...]]; irea:dict[float,float]
class BioSimulator:
    def __init__(self,circuit:Circuit,energy_levels:Iterable[float]):
        self.circuit=circuit; self.energy_levels=tuple(float(x) for x in energy_levels)
        if not self.energy_levels or any(not 0<=x<=1 for x in self.energy_levels): raise ValueError("invalid energy levels")
    def run_stress_sweep(self,initial_conditions:Iterable[Sequence[float]],t_end=50,dt=.02,attractor_tol=.10):
        initials=tuple(tuple(x) for x in initial_conditions)
        if not initials: raise ValueError("initial conditions required")
        attrs={b:_cluster([integrate(self.circuit,x,b,t_end,dt) for x in initials],attractor_tol) for b in self.energy_levels}
        ref=max(1,len(attrs[max(self.energy_levels)])); reductions={b:max(0.0,1-len(a)/ref) for b,a in attrs.items()}
        return SweepReport(attrs,reductions)
