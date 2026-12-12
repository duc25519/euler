#!/usr/bin/env python
# coding: utf-8

# cba to learn how to implement this function
# 
# 
# https://en.wikipedia.org/wiki/Partition_function_(number_theory)
# 

# In[14]:


from math import sqrt, ceil
from functools import cache

def pow_neg_1(k: int) -> int:
    return 1 if k % 2 == 0 else -1

@cache
def P(n: int) -> int:
    if n < 0: return 0
    elif n == 0: return 1
    v = (sqrt(24 * n + 1) + 1) / 6

    z = int(round(v)) + 4 # normalization
    t = 0
    for k in range(1, z):
        t += pow_neg_1(k + 1) * (P(n - (k * (3 * k - 1) // 2)) + P(n - (k * (3 * k + 1) // 2)))
        t %= (10 ** 6)
    return t

P(1000)


# In[15]:


i = 2
while P(i) != 0:
    i += 1
i


# In[ ]:




