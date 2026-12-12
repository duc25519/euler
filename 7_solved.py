#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np 


# Algorithm: just brute force for it lol

# In[2]:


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


# In[6]:


n = 10001
t = 2
while n > 0:
    if small_miller_rabin(t):
        n -= 1
    t += 1
print(t - 1)


# In[ ]:




