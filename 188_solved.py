#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: I guess I just implement the recursion?

# In[4]:


def hyperexp(a: int, b: int, c: int) -> int:
    if b == 1: return a % c
    return pow(a, hyperexp(a, b - 1, c), c)


hyperexp(3, 3, 10 ** 8) == 7625597484987 % (10 ** 8)


# In[5]:


# if it works, don't question it
print(hyperexp(1777, 2855, 10 ** 8))


# In[ ]:




