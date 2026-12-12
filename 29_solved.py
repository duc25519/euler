#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math


# In[3]:


import numpy as np


# In[4]:


s = set()
for i in range(2, 101):
    for j in range(2, 101):
        s.add(i ** j)
len(s)


# In[ ]:




