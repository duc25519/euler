#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Use the algorithm in [cp-algo](https://cp-algorithms.com/algebra/phi-function.html#etf_1_to_n) to mass calculate phi function to check for permutations, then check for mins

# In[2]:


n = 10 ** 7
phi = [i for i in range(n + 1)]
for i in range(2, n + 1):
    if phi[i] == i:
        for j in range(i, n + 1, i):
            phi[j] -= phi[j] // i


# In[4]:


# permutation check
def is_permutation(a: int, b: int) -> bool:
    return sorted(str(a)) == sorted(str(b))

is_permutation(87109, phi[87109])


# In[6]:


f = float("inf")
idx = 0
for i in range(2, len(phi)):
    if is_permutation(i, phi[i]) and i / phi[i] < f:
        f = i / phi[i]
        idx = i
idx


# In[ ]:




