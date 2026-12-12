#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: idk just construct them. Note no leading zeros, so no zeros at the end of any number.

# In[3]:


v = 0
t = 0
for i in range(1, 10 ** 9):
    if i % 10 != 0:
        t = 1
        a = i + int(str(i)[::-1])
        while a > 0:
            if a % 2 == 0:
                t = 0
                break
            a //= 10
        v += t
v


# In[ ]:




