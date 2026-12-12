#!/usr/bin/env python
# coding: utf-8

# From: https://oeis.org/A147811
# 
# These numbers are of the form $p * (p + d) * (p + \frac{p^2 + 1}{d})$, with $p$ any positive integer and $d$ a divisor of $p^2 + 1$ 

# In[3]:


from math import isqrt
def divisors(n: int) -> list[int]:
    l = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            d = n // i
            if d == i: l.append(i)
            elif d != i:
                l.append(d)
                l.append(i)
    return list(sorted(l))

divisors(30)    


# In[ ]:


s = set()

p = 1
while len(s) < 150_000:
    for d in 

