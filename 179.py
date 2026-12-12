#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


t = [1 for i in range(10 ** 7 + 1)]


# In[3]:


for i in range(2, len(t)):
    for j in range(i, len(t), i):
        t[j] += 1
t[14]


# In[4]:


t[15]


# In[5]:


z = 0
for i in range(2, len(t)):
    if i + 1 < len(t) and t[i] == t[i + 1]:
        z += 1
        print(i, ":", t[i])
        print(i + 1, ":", t[i + 1])
        print("\n")
print(z)


# In[ ]:


z


# In[ ]:




