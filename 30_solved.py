#!/usr/bin/env python
# coding: utf-8

# In[3]:


t = 0
for i in range(2, 10 ** 6):
    if i == sum([int(j) ** 5 for j in str(i)]):
        print(i)
        t += i


# In[4]:


t


# In[ ]:




