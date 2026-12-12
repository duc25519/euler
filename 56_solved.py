#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math


# Algorithm: just calculate it all out lol

# In[3]:


t = 0
for a in range(1, 100):
    for b in range(1, 100):
        t = max(t, sum([int(i) for i in str(a ** b)]))
t


# In[ ]:




