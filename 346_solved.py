#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[2]:


def base_repunit(b: int, n: int) -> list[int]:
    t = 0
    a = 1
    l: list[int] = []
    while t <= n:
        t += a
        l.append(t)
        a *= b
    return l[:-1]

base_repunit(6, 259)


# In[3]:


base_repunit(13, 10 ** 12)


# The Goormaghtigh conjecture turns out $31$ and $8191$ are the only numbers that have the repunit representations with at least 3 digits in 2 differnet bases, so we can assume all other repunit are equivalent to $11$ in some other bases
#  

# In[4]:


t = 31 + 8191


# In[8]:


for i in range(2, 2000):
    print(i, base_repunit(i, 10 ** 12))


# In[12]:


i = 2
while len(base_repunit(i, 10 ** 12)) > 2:
    i += 1
print(i)


# In[20]:


# so every nuber is a repunit
n = 10 ** 12
s = set()
s.add(1)
for i in range(2, math.isqrt(n) + 1):
    # accumulate
    t = 1 + i + i * i
    a = i * i
    while t <= n:
        s.add(t)
        a *= i
        t += a

print(len(s))
print(sum(s))
# print(s)


# In[ ]:




