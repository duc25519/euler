#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: use Python's `pow` function, apparently `pow(a: int, b: int, c: int) -> int` returns $a^b \mod c$, dope

# In[2]:


t = 0
for i in range(1, 1001):
    t += pow(i, i, 10 ** 10)
    t %= 10 ** 10
print(t % (10 ** 10))


# In[ ]:




