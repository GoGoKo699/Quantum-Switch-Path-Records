#!/usr/bin/env python3
"""Cyclic interference by direct products of Pauli matrices."""
from itertools import product
import numpy as np
pauli=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
for n in range(2,6):
    rate=bell=0
    for w in product(range(4),repeat=n):
        amp=0
        for j in range(n):
            prod=np.eye(2)
            for i in w[j:]+w[:j]:
                prod=pauli[i]@prod
            amp=amp+prod/n
        rate+=np.trace(amp@amp.conj().T).real/(2*4**n)
        bell+=abs(np.trace(amp))**2/(4*4**n)
    print(n,rate,bell)
    assert abs(rate-(1+3/n)/4)<1e-11 and abs(bell-.25)<1e-11
for k in range(1,7):
    count=[0]*4
    for colors in product([1,2,3],repeat=k):
        a=0
        for b in colors:
            a^=b
        count[a]+=1
    assert abs(count[0]/3**k-(1+3*(-1/3)**k)/4)<1e-12
    assert max(count)*3<=3**k
