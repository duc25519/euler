#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math, sys, os, itertools
import numpy as np


# In[2]:


def g(n: int) -> int:
    for i in range(math.isqrt(n) + 2, 0, -1):
        if n % (i * i) == 0:
            return i * i
l = [g(i) for i in range(1, 101)]
for i, v in enumerate(l):
    print(i + 1, v)


# In[6]:


import numpy as np
np.iinfo(np.int64).max > 2 * (5 * 10 ** 7)


# In[14]:


a = np.int64(2)

np.pow(a, 1000, 3)


# In[ ]:




