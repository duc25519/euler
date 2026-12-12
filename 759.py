#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import functools
import numpy as np0p


# In[14]:


n = 1000
f = [0 for i in range(n)]
f[1] = 1


for i in range(1, 1000):
    if i == 1: f[i] = 1
    elif i % 2 == 0:
        f[i] = 2 * f[i // 2]
    elif i % 2 == 1:
        z = i // 2
        f[i] = (2*z + 1) * f[z] * (z + 1) // z
    print(i, f[i] // i)



# In[10]:


d: dict[int, list[int]] = {}
for i in range(1000):
    d[i] = []
for i in range(1000):
    d[f(i) // i].append(i)

for i in range(1000):
    if len(d[i]) > 0:
        print(i, len(d[i]))


# In[ ]:




