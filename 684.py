#!/usr/bin/env python
# coding: utf-8

# In[5]:


import math

def s(x: int) -> int:
    return int(("9" * (x // 9) + str(x % 9) if x % 9 > 0 else "")[::-1]) 


# In[7]:


import functools

@functools.cache
def fib(n: int) -> int:
    return 1 if n < 2 else fib(n - 1) + fib(n - 2)


# In[8]:


fib(90)


# In[9]:


fib(3)


# In[ ]:




