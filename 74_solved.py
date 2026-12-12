#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# ALgorithm: just run every chain 5mario

# In[2]:


def sum_of_factorial_of_digits(n: int) -> int:
    return sum([math.factorial(int(i)) for i in str(n)])

sum_of_factorial_of_digits(145)


# Precompute the entries of the chains to use later

# In[3]:


l = [sum_of_factorial_of_digits(i) for i in range(10 ** 7)]


# In[4]:


def chain_length(n: int) -> int:
    s = set()
    t = 0
    while True:
        s.add(n)
        n = l[n]
        t += 1
        if n in s:
            return t
chain_length(69)


# In[5]:


t = 0
for i in range(10 ** 6):
    if chain_length(i) == 60:
        t += 1
        print(i)
print(t)


# In[6]:


t


# In[ ]:




