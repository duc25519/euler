#!/usr/bin/env python
# coding: utf-8

# Formula: https://en.wikipedia.org/wiki/Partition_function_(number_theory)#Recurrence_relations, with P(1) = 1

# In[5]:


from functools import cache
from math import sqrt

def pow_neg_1(k: int) -> int:
    return 1 if k % 2 == 0 else -1

@cache
def P(n: int) -> int:
    if n < 0: return 0
    elif n == 0: return 1
    v = (sqrt(24 * n + 1) + 1) / 6

    z = round(v) + 4 # normalization
    t = 0
    for k in range(1, z):
        t += pow_neg_1(k + 1) * (P(n - (k * (3 * k - 1) // 2)) + P(n - (k * (3 * k + 1) // 2)))
    return t

P(5)


# In[6]:


P(100) - 1


# 
