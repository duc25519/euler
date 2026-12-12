#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: we can compute $\text{rad}(n)$ via $$\text{rad}(n) = \prod_{p | n} p$$
# 
# But first, we need to generate primes

# In[2]:


# should use the sieve but instead I'm a lazy 
# never mind just sieve it
n = 10 ** 5
l = [True for i in range(n)]
l[0] = False
l[1] = False
for i in range(2, math.isqrt(n) + 1):
    for j in range(i * i, n, i):
        l[j] = False
z = []
for i in range(len(l)):
    if l[i]:
        z.append(i)
print(len(z))
print(z[:10])


# In[3]:


def rad(n: int) -> int:
    t = 1
    for i in z:
        if n % i == 0:
            t *= i
        elif i > n:
            break
    return t

rad(504)


# In[4]:


# and now we sort
v = [(n, rad(n)) for n in range(1, 10**5 + 1)]
v.sort(key = lambda x: (x[1], x[0]))
v


# In[5]:


v[10000 - 1] # because python uses zero indexing


# In[ ]:




