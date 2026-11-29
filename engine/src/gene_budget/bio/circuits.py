from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol


def energy_factor(b:float, km:float)->float:
    if not 0<=b<=1 or km<=0: raise ValueError("invalid energy coupling")
    return b/(km+b)
class Circuit(Protocol):
    dimension:int
    def derivative(self,t:float,y:Sequence[float],energy:float)->tuple[float,...]: ...
@dataclass(frozen=True)
class ToggleSwitch:
    alpha1:float=4; alpha2:float=4; hill:float=2; decay:float=1; km:float=.15; dimension:int=2
    def derivative(self,t,y,energy):
        u,v=y; f=energy_factor(energy,self.km)
        return (f*self.alpha1/(1+max(v,0)**self.hill)-self.decay*u, f*self.alpha2/(1+max(u,0)**self.hill)-self.decay*v)
@dataclass(frozen=True)
class Repressilator:
    alpha:float=8; hill:float=2; decay:float=1; km:float=.15; dimension:int=3
    def derivative(self,t,y,energy):
        a,b,c=y; f=energy_factor(energy,self.km)
        return (f*self.alpha/(1+max(c,0)**self.hill)-self.decay*a,f*self.alpha/(1+max(a,0)**self.hill)-self.decay*b,f*self.alpha/(1+max(b,0)**self.hill)-self.decay*c)
@dataclass(frozen=True)
class FeedForwardLoop:
    alpha:float=4; activation_k:float=1; decay:float=1; km:float=.15; input_signal:float=1; dimension:int=3
    def derivative(self,t,y,energy):
        x,yv,z=y; f=energy_factor(energy,self.km); act=lambda q:q/(self.activation_k+max(q,0))
        return (f*self.alpha*self.input_signal-self.decay*x,f*self.alpha*act(x)-self.decay*yv,f*self.alpha*act(x)*act(yv)-self.decay*z)
