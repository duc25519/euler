#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[ ]:


def cos_pi_sqrt_n(n: int) -> float:
    a = math.sqrt(abs(n))
    if n < 0:
        return math.cosh(a * math.pi)

    else:
        return math.cos(a * math.pi)


# In[ ]:





# In[9]:


def is_not_square(n: int) -> bool:
    return n < 0 or math.isqrt(n) ** 2 != n

def dist(a: float) -> float:
    return abs(a - round(a))

v = float("inf")
n = 0

for i in range(1, 10 ** 3 + 1):
    # z = dist(math.cos(math.pi * math.sqrt(i)))
    # print(f"Value at i = {i}: {z}")
    if is_not_square(i):
        # print(f"Value at i ={i}: {z}")
        z = dist(cos_pi_sqrt_n(n))
        if z < v:
            print(f"New min: {z} at i = {i}")
            v = z
            n = i
n


# In[11]:


import cmath
cmath.exp(complex(0, math.pi))


# In[ ]:




