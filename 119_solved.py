#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# For this problem, just generate a bunch of numbers idk

# In[19]:


s = list()
for i in range(1, 300):
    for j in range(1, 300):
        a = i ** j
        if a > 10 and sum([int(k) for k in str(a)]) == i:
            # print(i, a)
            s.append(a)
len(s)


# In[20]:


512 in s


# In[26]:


s.sort()
print(s[30 - 1])


# In[ ]:




