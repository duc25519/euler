#!/usr/bin/env python
# coding: utf-8

# In[1]:


# this is seriously stupid
import math
import numpy as np


# First we construct the number $n$ such that for $p, p \ | \ R(n)$

# In[2]:


def repunit_min_div(p: int) -> int:
    a = 1
    t = 1
    if p % 2 == 0 or p % 5 == 0: return -1
    while a != 0:
        a = (10 * a + 1) % p
        t += 1
    return t

repunit_min_div(21401)


# In[3]:


def small_miller_rabin(n: int) -> bool:
    p = [2, 3, 5, 7]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in p:
        if n == i:
            return True
        elif n % i == 0:
            return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1:
                return False
            x = y
        if y != 1:
            return False
    return True


small_miller_rabin(10 ** 9 + 7)


# Now we use the formula if $R(m) \ | \ R(n) \Leftrightarrow m \ | \ n$

# In[4]:


z = 40
i = 5
b = []
while z > 0:
    for j in [i, i + 2]:
        if small_miller_rabin(j):
            a = repunit_min_div(j)
            if a > -1 and pow(10, 9, a) == 0:
                z -= 1
                b.append(j)
    i += 6
print(b)


# In[5]:


len(b)


# In[6]:


sum(b)


# In[ ]:




