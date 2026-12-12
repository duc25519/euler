#!/usr/bin/env python
# coding: utf-8

# In[5]:


import math


# Algorithm: brute force to check basically
# 

# In[6]:


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    elif 2 <= n <= 3:
        return True
    else:
        if n % 2 == 0 or n % 3 == 0:
            return False

        a = math.isqrt(n) + 2
        for i in range(5, a, 6):
            if n % i == 0 or n % (i + 2) == 0:
                return False
        return True

is_prime(10**9 + 7)


# In[11]:


def prime_streak(a: int, b: int) -> int:
    f = lambda n: n * n + a * n + b
    t = 0
    while is_prime(f(t)): t += 1
    return t

prime_streak(1,4)


# In[12]:


m = 0
z = 0
for a in range(-999, 1000):
    for b in range(-1000, 1001):
        v = prime_streak(a, b)
        if v > z:
            print(a, b, v)
            z = prime_streak(a, b)
            m = a * b


# In[13]:


m


# In[ ]:




