#!/usr/bin/env python
# coding: utf-8

# In[2]:


# is this what I think it is

def S(n: int) -> int:
    t = 0
    for i in range(1, n + 1):
        z = n // i - 1
        t += i * pow(2, z)
    return t

S(10)


# In[ ]:




