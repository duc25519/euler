#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: yeah same as 74, just with a change

# In[2]:


def square_digit_sum(n: int) -> int:
    return sum([int(i) * int(i) for i in str(n)])


# In[3]:


l = [square_digit_sum(i) for i in range(10 ** 7)]


# In[5]:


v = 0
for i in range(1, 10 ** 7):
    t = i
    while t != 1 and t != 89:
        t = l[t]
    if t == 89:
        v += 1
v


# In[ ]:




