#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np
import itertools


# ALgorithm for 41: just iterate over all of them...

# In[2]:


def is_prime(n: int) -> int:
    if n < 2: return False
    elif 2 < n < 4: return True
    else:
        if n % 2 == 0 or n % 3 == 0: return False
        i: int = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True


# In[3]:


is_prime(1001)


# In[4]:


t = 0
for i in [itertools.permutations(range(1, j + 1)) for j in range(1, 9)]:
    # a = list(i)
    for j in list(i):
        s = int("".join([str(k) for k in j]))
        if is_prime(s):
            t = max(t, s)
print(t)


# In[ ]:




