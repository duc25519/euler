#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math


# In[ ]:


t = 0
for a in range(1, 1000):
    for b in range(1, 1000):
        c = 1000 - a - b
        if a * a + b * b == c * c:
            t = a * b * c
            break
t


# In[ ]:




