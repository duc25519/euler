#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: yeah just factor that number

# In[2]:


n = 600851475143
l = []
for i in [2, 3]:
    while n % i == 0:
        n //= i
        l.append(i)

i = 5
while n > 1:
    for j in [i, i + 2]:
        while n % j == 0:
            n //= j
            l.append(j)
    i += 6
print(l)


# In[ ]:




