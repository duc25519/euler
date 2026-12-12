#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[8]:


def is_cyclic(s: str) -> bool:
    n: int = len(s)
    p = int(s.lstrip('0')) # for multiply
    for i in range(2, n + 1):
        v = str(p * i)
        if len(v) < n:
            v = "0" * (n - len(v)) + v
        if sorted(v) != sorted(s):
            # print(i)
            return False
    return True


is_cyclic("0588235294117647")


# In[9]:


a = 0
while True:
    s = "00000000137" + str(a) + "56789"
    if is_cyclic(s): 
        print(s)
        break
    a += 1


# In[13]:


l = [7, 17, 19, 23, 29, 47, 59, 61, 97, 109, 113, 131, 149, 167, 179, 181, 193, 223, 229, 233, 257, 263, 269, 313, 337, 367, 379, 383, 389, 419, 433,
     461, 487, 491, 499, 503, 509, 541, 571, 577, 593, 619, 647, 659, 701, 709, 727, 743, 811, 821, 823, 857, 863, 887, 937, 941, 953, 971, 977, 983,
]
for i in l:
    a = str((10 ** i - 1) // i)
    s = "".join(sorted(a))
    print(s[-5:])
    if s.endswith("56789"):
        print(s)


# In[ ]:




