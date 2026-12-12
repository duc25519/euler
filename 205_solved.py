#!/usr/bin/env python
# coding: utf-8

# In[1]:


p = [0 for _ in range(4 * 9 + 1)]
c = [0 for _ in range(6 * 6 + 1)]


# In[2]:


from itertools import product
for i in product(range(1, 5), repeat=9):
    p[sum(i)] += 1
for i in product(range(1, 7), repeat=6):
    c[sum(i)] += 1


# In[14]:


p


# In[15]:


np = sum(p)
nc = sum(c)
assert len(p) == len(c)
f = 0
for i in range(1, len(p)):
    for j in range(i + 1, len(c)):
        f += p[j] / np * c[i] / nc
f



# In[16]:


round(f, 7)


# In[ ]:




