#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: yeah just find these digits and add them
# 

# In[2]:


s = ""
t = 1
while len(s) < 10 ** 6:
    s += str(t)
    t += 1



# In[11]:


t = 1
for i in range(1, 7):
    t *= int(s[10 ** i - 1])
    # print(i, s[i - 1])
t


# In[ ]:




