#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[15]:


import matplotlib.pyplot as plt
def r(p: int) -> int:
    t = 1
    x = []
    y = []
    for i in range(p):
        v = (pow(i, 3, p) - 3 * i + 4) % p

        # if i % 10 ** 7 == 0: 
        print(i, v)
        t = (t * v) % p
        x.append(i)
        y.append(v)
    plt.plot(x, y)
    return t

r(31)


# In[ ]:




