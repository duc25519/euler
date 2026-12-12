#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


t = 0
s = 0
for i in range(1, 101):
    s += i * i
    t += i
print(t * t - s)


# In[ ]:




