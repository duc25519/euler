#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[ ]:


import itertoolsr

def S(n: int, debug: bool = False) -> int



# In[2]:


def is_near_power_sum(n: int) -> int:
    s = [int(i) for i in str(n)]
    a = len(s)
    v = sum([i ** a for i in s])
    if v == n - 1: return -1
    elif v == n + 1: return 1
    else: return 0

is_near_power_sum(35)


# In[3]:


t = 0
for i in range(10 ** 7 + 1, 10 ** 8 + 1):
    z = is_near_power_sum(i)
    if z != 0:
        print(i, z)
        t += i
print(f"\n{t}")


# In[ ]:





# In[ ]:




