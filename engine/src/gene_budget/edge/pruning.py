from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import TypeVar

T=TypeVar("T")
def prune_ranked(items:Iterable[T],keep:int,key=None)->list[T]:
    if keep<1: raise ValueError("keep must be >=1")
    values=sorted(items,key=key,reverse=True) if key else list(items)
    return values[:keep]
def compress_vector(values:Sequence[float],level:int)->tuple[float,...]:
    if level<1: raise ValueError("level must be >=1")
    if not values:return ()
    return tuple(sum(values[i:i+level])/len(values[i:i+level]) for i in range(0,len(values),level))
