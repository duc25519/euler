#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math
import numpy as np


# Algorithm: just check the frequency of bouncy numbers AlsOb

# In[1]:


# fuck it
i = 0
n = 0
t = 99
while True:
    n += 1
    v = "".join(sorted(str(n)))
    s = str(n)
    if s != v and s != v[::-1]:
        i += 1
    if i * 100 == n * t: # i / n = t/ 100
        print(n)
        break



# In[ ]:




