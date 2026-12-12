#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
import numpy as np


# Approach: We note that for integer $n$:
# 
# $$
# \sum_{d | n} 2^{\omega(d)} = d(n^2)
# $$
# 
# where $d(n)$ is the number of divisors of $n$: if $n = \prod_{i=1}^{\omega(n)} {p_i}^{a_i}$ for all $p_i$ prime, then
# 
# $$
# d(n) = \prod_{i=1}^{\omega(n)} (a_i + 1)
# $$
# 
# Thus it is sufficient to obtain a factorization of $n$, then multiply all the exponents by $2$ (corresponding to factorization of $n^2$)
# 

# Factorization can be achieved with Legendre's formula

# In[15]:


from sympy import factor, factorint

factorint(2 * 3 * 5 *  7)


# In[ ]:


M = 1000000087
N = 10_000_000
t = 1

q = 0

d = {}
for i in range(2, N + 1):
    z: dict[int, int] = dict(factorint(i))
    for key in z:
        if d.get(key) is None:
            d[key] = z[key]
        else:
            d[key] += z[key]
    t = 1
    for k, v in d.items():
        t = t * (2 * v + 1) % M
    q = (q + t) % M
q



# In[ ]:




