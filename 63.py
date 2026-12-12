#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


print(1)


# In[13]:


# number of digits

i = 1
t = 0
s = set()
for i in range(1, 100):
    for j in range(1, 100):
        if len(str(i ** j)) == j and (i, j) not in s:
            t += 1
            s.add((i, j))
t


# In[14]:


s


# In[ ]:




