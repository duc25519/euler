#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: calculate the number of right triangles with that parameter or something like that

# In[4]:


def number_of_solutions(n: int) -> int:
    t = 0
    for i in range(1, n):
        for j in range(i + 1, n - i):
            a = i * i + j * j
            c = n - (i + j) # parameter is fixed
            if c * c == a and i + j + c == n:
                t += 1
    return t

number_of_solutions(120)


# In[5]:


l = [number_of_solutions(p) for p in range(1001)]
print(l.index(max(l)))


# In[ ]:


# can be optimized but idc

