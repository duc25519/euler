#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math, itertools


# To check if a number is square free, we check its factored dict and then check if the value for every key is $1$

# In[15]:


# build factors
# first 51 rows -> 50
from typing import Dict, Any
def factor(n: int) -> Dict[int, int]:
    d: Dict[int, int] = {}
    while n % 2 == 0:
        d[2] = 1 if d.get(2) is None else d[2] + 1
        n //= 2
    while n % 3 == 0:
        d[3] = 1 if d.get(3) is None else d[3] + 1
        n //= 3

    i = 5
    while n > 1:
        while n % i == 0:
            d[i] = 1 if d.get(i) is None else d[i] + 1
            n //= i
        while n % (i + 2) == 0:
            d[i + 2] = 1 if d.get(i + 2) is None else d[i + 2] + 1
            n //= (i + 2)
        i += 6
    return d

def to_int(obj: Any) -> int:
    return int(obj) if obj is not None else 0


def concat_factor_dict(a: Dict[int, int], b: Dict[int, int]):
    result: Dict[int, int] = {}
    for key in itertools.chain(a.keys(), b.keys()):
        result[key] = to_int(a.get(key)) + to_int(b.get(key))
    return result



l = [{}]
for i in range(1, 51):
    l.append(concat_factor_dict(l[-1], factor(i)))

l[2]


# In[11]:


l[5]


# In[20]:


def factor_binom(n: int, k: int) -> Dict[int, int]:
    if n == k:
        return {1: 1}
    # global l
    z = l[n].copy()
    print(z)
    for key in l[k]:
        z[key] -= l[k][key]
    for key in l[n - k]:

        z[key] -= l[n - k][key]
    return z

def sqfree_factor_binom(n: int, k: int) -> bool:
    if k >= n: return True
    z = factor_binom(n, k)
    for key in z:
        if z[key] > 1:
            return False
    return True

factor_binom(5, 2)


# In[19]:


factor(math.comb(5, 2))


# In[21]:


s = set()
for i in range(51):
    for j in range(i + 1):
        if sqfree_factor_binom(i, j):
            print(i, j, factor_binom(i, j), math.comb(i, j))
            s.add(math.comb(i, j))


# In[23]:


len(s)


# In[24]:


sum(s)


# In[ ]:




