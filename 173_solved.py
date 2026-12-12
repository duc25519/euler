#!/usr/bin/env python
# coding: utf-8

# If there are $n$ squares creating a laminae, and the outer square has side length $a$ and inner square has side length $b$, then $n = a^2 - b^2 = (a - b)(a + b)$
# 
# We can search all factors $d$ of $n$, $d \leq \sqrt{n}$, then solve the system $a - b = d$ and $a + b = \frac{n}{d}$

# In[14]:


import math
def number_of_square_laminae(n: int) -> int:
    s = set()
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


# In[16]:


t = 0
for i in range(1, 100 + 1):
    # print(i)
    t += number_of_square_laminae(i)
t


# In[17]:


t = 0
for i in range(1, 10 ** 6 + 1):
    # print(i)
    t += number_of_square_laminae(i)
t


# In[ ]:




