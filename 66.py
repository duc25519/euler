#!/usr/bin/env python
# coding: utf-8

# can you just brute force this

# In[4]:


import math 
from typing import Tuple
def is_square(n: int) -> bool:
    if n < 0: return False
    a = math.isqrt(n)
    return a * a == n 

def minimal_solution(d: int) -> Tuple[int, int]:
    # brute force lmao
    if is_square(d): return (-1, -1)
    i = 0
    while True:
        i += 1
        if is_square(1 + d * i * i):
            x = i
            y = math.isqrt(1 + d * i * i)
            return (y, x)

minimal_solution(3)


# In[5]:


t = -1
for i in range(1, 1001):
    t = max(t, minimal_solution(i)[0])
t


# In[ ]:




