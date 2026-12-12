#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Construct the $f(p) = \min n: p | R(n)$  like problem $132$

# In[2]:


def small_miller_rabin(n: int) -> bool:
    if n < 2:
        return False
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


# In[3]:


def min_repunit_div(p: int) -> int:
    a = 1
    t = 1
    if p % 2 == 0 or p % 5 == 0: return -2
    while a != 0:
        a = (10 * a  + 1) % p
        t += 1
    return t


# In[4]:


def p10_divisble(n: int) -> int:
    for i in [2, 5]:
        while n % i == 0:
            n //= i
    return n == 1

p10_divisble(20)


# In[5]:


l = [p for p in range(2, 10 ** 5) if small_miller_rabin(p)]
print(len(l), l[:20])


# In[11]:


p = 73
z = min_repunit_div(p)
print(z, p10_divisble(z))


# In[14]:


t = 0
for i in l:
    if not p10_divisble(min_repunit_div(i)):
        print(i)
        t += i
print(t)


# In[15]:


t


# In[ ]:




