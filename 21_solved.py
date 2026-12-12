#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: just iterate and calculate the sum of divisors, make sure to avoid duplicates or something, use a set, also check that the sum of divisors doesn't equal the number itself.

# In[4]:


def sum_of_divisors(n: int) -> int:
    t = 0
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            t += i
            if i * i != n:
                t += n // i
    return t - n # we included n in that sum above

sum_of_divisors(220)


# In[11]:


s = set()
for i in range(1, 10000):
    t = sum_of_divisors(i)
    if t < 10000 and t != i and sum_of_divisors(t) == i :
        s.add(i)
        s.add(t)
# for i in s:
#     print(i)
print(sum(s))


# In[ ]:


s

