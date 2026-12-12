#!/usr/bin/env python
# coding: utf-8

# In[2]:


from functools import cache

def C(n: int) -> int:
    if n == 1: return 0
    if n % 2 == 0:
        return C(n // 2) + 1
    return C(3 * n + 1) + 1

C(10)


# In[ ]:




