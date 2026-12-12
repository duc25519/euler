#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
import numpy as np


# In[3]:


def number_of_divisors(n: int) -> int:
    t = 0
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            if i * i != n: t += 2
        else: t += 1
    return t

number_of_divisors(3)


# In[5]:


def number_of_divisors_tri(n: int) -> int:
    d: dict[int, int] = {}
    t = n
    while t % 2 == 0:
        if d.get(2) == None: d[2] = 1
        else: d[2] += 1
        t //= 2

    while t % 3 == 0:
        if d.get(3) == None: d[3] = 1
        else: d[3] += 1
        t //= 3

    i = 5
    while t > 1:
        while t % i == 0:
            if d.get(i) == None: d[i] = 1
            else: d[i] += 1
            t //= i
        while t % (i + 2) == 0:
            if d.get(i + 2) == None: d[i + 2] = 1
            else: d[i + 2] += 1
            t //= i
        i += 6

    t = n + 1
    while t % 2 == 0:
        if d.get(2) == None: d[2] = 1
        else: d[2] += 1
        t //= 2

    while t % 3 == 0:
        if d.get(3) == None: d[3] = 1
        else: d[3] += 1
        t //= 3

    i = 5
    while t > 1:
        while t % i == 0:
            if d.get(i) == None: d[i] = 1
            else: d[i] += 1
            t //= i
        while t % (i + 2) == 0:
            if d.get(i + 2) == None: d[i + 2] = 1
            else: d[i + 2] += 1
            t //= i
        i += 6

    d[2] -= 1
    z = 1
    for i in d:
        z *= d[i] + 1
    return z

number_of_divisors_tri(7)



# In[ ]:


n = 6

while True:
    if number_of_divisors_tri(n) <= 500:
        n += 1


# In[ ]:




