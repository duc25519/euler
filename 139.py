#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math
def p(a: int, b: int) -> float:
    return a + b + math.hypot(a, b)

def is_square(n: int) -> bool:
    a = math.isqrt(n)
    return a * a == n

p(3, 4)


# In[ ]:


# WLOG, assume b >= a
MAX = 10 ** 8
a = 1
t = 0
while p(a, a +1) < MAX:
    a += 1



