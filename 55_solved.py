#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: just do what the problem statement said 5mario, note the limit of 50 iterations

# In[3]:


v = 0
for i in range(1, 10000):
    t = i
    a = 1
    for j in range(50):
        t = t + int(str(t)[::-1].lstrip("0")) # trim leading zeros
        if str(t) == str(t)[::-1]:
            a = 0
            break
    if a == 1:
        v += 1
v


# In[ ]:




