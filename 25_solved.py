#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: brute force that

# In[3]:


a, b = 1, 1
t = 2
while True:
    a, b = b, a + b
    t += 1
    if len(str(b)) >= 1000:
        print(t)
        break


# In[ ]:




