#!/usr/bin/env python
# coding: utf-8

# In[3]:


import math
def icbrt(n: int) -> int:
    return int(math.pow(n, 1/3))

def D(n: int) -> int:
    t = 0
    while n > 0:
        n -= icbrt(n) ** 3
        t += 1
    return t

D(100)


# In[5]:


for i in range(100):
    print(i, D(i))


# In[ ]:




