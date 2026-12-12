#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


n = 10 ** 6
t = [i for i in range(n + 1)]
for i in range(2, n + 1):
    if t[i] == i:
        for j in range(i, n + 1, i):
            t[j] -= t[j] // i
t


# In[3]:


t[3]


# In[5]:


f = [0 for i in range(n + 1)]
for i in range(2, n + 1):
    f[i] = 1 + f[t[i]] 

f[100]



# In[6]:


max(f)


# In[7]:


f.index(max(f))


# In[8]:


sum(f) / len(f)


# In[18]:


import matplotlib.pyplot as plt
fig = plt.figure(figsize=(12, 8))

# plt.xticks(range(n + 1))
# plt.yticks()

plt.scatter(range(n + 1), f, s=1)
# plt.plot(range(n + 1), f,"o", s=11)


# In[ ]:




