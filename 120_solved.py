#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# ALgorithm: Just use `pow` lol

# In[2]:


def r_max(a: int) -> int:
    t = 0
    x = 1
    y = 1
    s = a * a
    for _ in range(s):
        x = (x * (a - 1)) % s
        y = (y * (a + 1)) % s
        t = max(t, (x + y) % s)
    return t

r_max(7)


# In[3]:


t = 0
for i in range(3, 1001):
    t += r_max(i)
t


# In[ ]:




