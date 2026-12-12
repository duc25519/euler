#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math


# In[3]:


t: list[bool] = [True for i in range(10 ** 7 + 1)]
for i in range(2, math.isqrt(len(t)) + 1):
    if t[i]:
        for j in range(i * i, len(t), i):
            t[j] = False
l = [i for i in range(2, len(t)) if t[i]]
print(l[:10])


# In[17]:


m = [0 for i in range(len(t))]
m[0] = 1


# In[18]:


for i in range(2, 100):
    for j in l:
        if j > i / 2:
            break
        m[i] += m[i - j]

m[10]


# In[19]:


m[5]


# In[ ]:




