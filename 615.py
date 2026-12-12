#!/usr/bin/env python
# coding: utf-8

# In[6]:


from sympy import factorint
import math


# In[11]:


def expand(d: dict[any, int]) -> list[any]:
    v: list[any] = []
    for i in d:
        v += [i for _ in range(d[i])]
    return v

expand(factorint(32))



# In[12]:


for i in range(1000):
    z = expand(factorint(i))
    if len(z) >= 5:
        print(i, z)


# In[13]:


3 ** 5


# In[ ]:




