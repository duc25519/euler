#!/usr/bin/env python
# coding: utf-8

# In[1]:


import functools


# In[3]:


@functools.cache
def collatz_length(n: int) -> int:
    if n <= 1: return 1
    elif n % 2 == 0: return 1 + collatz_length(n // 2)
    else: return 1 + collatz_length(3 * n + 1)

collatz_length(13)


# In[6]:


t = 0
z = 0
for i in range(1, 10 ** 6):
    if collatz_length(i) > t:
        t = collatz_length(i)
        z = i 
z


# In[ ]:




