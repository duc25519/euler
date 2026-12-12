#!/usr/bin/env python
# coding: utf-8

# Sympy abuse
# 

# In[46]:


from sympy import log, nsolve, sieve, symbols


def find(p: float, c: float) -> float:
    # solve for n: p log(n) + n log(p) = c
    # p = symbols('p')
    # c = symbols('c')
    n = symbols('n', positive=True)
    return float(nsolve(p * log(n) + n * log(p) - c, n, 1))

find(2, log(800))


# In[47]:


from cmath import isclose
from bisect import bisect_left

def bisect_index(l: list[int], a: float) -> int:
    # find index max leq some value
    z = bisect_left(l, a)

    if z >= len(l):
        return len(l) - 1
    return z if isclose(l[z], a) else z - 1

print(bisect_index([2, 4, 6, 7, 8], 10.5))
print(bisect_index([2, 4, 6, 7, 8],3.5))


# We consider $p < q$

# In[48]:


N = 800
# C = N * log(N)
C = N * log(N)
sieve._reset()
sieve.extend(find(2, C))
l = list(sieve._list)
len(l)

t = 0
for i, v in enumerate(l):
    z=  find(v, C)
    q = bisect_index(l, z)
    if 2 * v * log(v) > C or v > C or i > q: break
    a = q - i 
    print(i, v, z)
    t += q - i
t 





# In[17]:


float(find(2, 800800 * log(800800)))


# In[49]:


N = 800800
# C = N * log(N)
C = N * log(N)
# sieve._reset()
sieve.extend(find(2, C))
l = list(sieve._list)
len(l)

t = 0
for i, v in enumerate(l):
    z=  find(v, C)
    q = bisect_index(l, z)
    if 2 * v * log(v) > C or v > C or i > q: break
    a = q - i 
    print(i, v, z)
    t += q - i
t 


# In[ ]:




