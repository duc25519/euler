#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math


# In[2]:


l = [1, 2, 5, 10, 20, 50, 100, 200]


# In[4]:


t = [0 for _ in range(201)]
t[0] = 1

for j in l:
    for i in range(j, 201):
        if i - j >= 0:
            t[i] += t[i - j]
t[200]


# In[ ]:




