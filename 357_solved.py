#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: brute force lol

# In[2]:


def small_miller_rabin(n: int) -> bool:
    if n < 2:
        return False
    p = [2, 3, 5, 7, 11]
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


def has_property(n: int) -> bool:
    for k in range(1, math.isqrt(n) + 1):
        if n % k == 0 and not small_miller_rabin(k + n // k):
            return False
    return True

has_property(4)


# In[6]:


# 2 holds
t = 2


for i in range(5, 10 ** 8, 6):
    # we assume primes
    for j in [i, i + 2]:
        # n = j - 1 can't be divisible by 4, otherwise 2 + n / 2 is divisible by 2
        n = j - 1
        if n % 4 != 0 and has_property(n):
            print(n)
            t += n
print(t)


# In[7]:


t


# In[8]:


t + 1


# In[ ]:




