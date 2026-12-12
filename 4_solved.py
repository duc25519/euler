#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math
import numpy as np


# In[2]:


t =0 
for i in range(100, 1000):
    for j in range(100, 1000):
        n = i * j
        s = str(n)
        if s == s[::-1] and n > t:
            t = n
print(t)        


# In[ ]:




