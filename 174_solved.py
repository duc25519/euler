#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
def number_of_square_laminae(n: int) -> int:
    # s = set()
    z = math.isqrt(n) + 1
    t = 0
    for i in range(2, z):
        if n % i == 0 and i * i != n:
            d = i
            v = n // i
            # a + b = v, a - b = d, so that means 2a = v + d
            if d < v and (v + d) % 2 == 0 and (v - d) % 2 == 0:
                a = (d + v) // 2
                b = a - d
                # symmetric, so a and b must be both odd or both even
                if a % 2 == b % 2:
                    # print(a, b)
                    t += 1
    return t

number_of_square_laminae(32)


# In[3]:


t = 0
for i in range(1, 10 ** 6 + 1):
    if number_of_square_laminae(i) == 15:
        t += 1
t


# In[ ]:




