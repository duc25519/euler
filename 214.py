#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: Use the sae cp-algo algorithm to mass compute phis

# In[2]:


n = 4 * 10 ** 7
p = [i for i in range(n + 1)]
for i in range(2, n + 1):
    if p[i] == i:
        for j in range(i, n + 1, i):
            p[j] -= p[j] // i 


# In[3]:


p[5]


# In[4]:


def phi_chain_length(n: int) -> int:
    global p
    t = 1
    while n != 1:
        n = p[n]
        t += 1
    return t

phi_chain_length(5)



# In[5]:


z = [True for i in range(n + 1)]
z[0] = False
z[1] = False
for i in range(2, math.isqrt(n) + 1):
    if z[i]:
        for j in range(i * i, n + 1, i):
            z[j] = False
m = [i for i in range(n + 1) if z[i]]
print(m[:10])
print(len(m))


# In[6]:


# alternative prime: a number p is prime if phi(p) == p - 1
u = [i for i in range(n + 1) if p[i] == i - 1]
print(u[:10])
print(len(u))


# In[7]:


c = [0 for i in range(n + 1)]
c[1] = 1
for i in range(2, n + 1):
    c[i] = c[p[i]] + 1
print(c[5])


# In[8]:


m


# In[9]:


t = 0
for i in m:
    z = phi_chain_length(i)
    print(i, z)
    if z == 25:
        t += i
print(t)


# In[10]:


t


# In[ ]:




