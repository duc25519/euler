#!/usr/bin/env python
# coding: utf-8

# In[10]:


import math


# Algorithm: sieve + brute force

# In[11]:


# sieve
n = 10 ** 4 + 1
l = [True for i in range(10 ** 4 + 1)]
l[0] = l[1] = False
for i in range(2, math.isqrt(n + 1) + 2):
    if l[i]:
        for j in range(i * i, n, i):
            l[j] = False
m = [i for i in range(n) if l[i]]
m[:10]


# In[21]:


import bisect
k = bisect.bisect_left(m, 1000)
k


# In[24]:


for i in range(k, len(m)):
    for j in range(i + 1, len(m)):
        a = (m[i] + m[j])
        if a % 2 != 0:
            raise Exception(f"i = {i}, j = {j}, m[i] = {m[i]}, m[j] = {m[j]}, m[i] + m[j] = {m[i] + m[j]} not divisible by 2")
        z = a // 2
        v = bisect.bisect_left(m, z)
        if m[v] == z:
            # print(m[i], m[v], m[j])
            # print(sorted(str(m[i])))
            if sorted(str(m[i])) == sorted(str(m[v])) == sorted(str(m[j])):
                print(m[i],  m[v], m[j])
                print("".join(str(s) for s in [m[i], m[v], m[j]]))


# In[ ]:




