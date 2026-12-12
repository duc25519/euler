#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math 


# Algorithm: since the set is not too large, we look for abundant numbers and try to search over them

# In[2]:


def sum_of_divisors(n: int) -> int:
    t = 0
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            t += i
            if i * i != n:
                t += n // i
    return t - n  # we included n in that sum above


sum_of_divisors(220)


# In[5]:


abundant = [i for i in range(1, 30000) if sum_of_divisors(i) > i]
print(len(abundant))
print(abundant[:10])


# In[6]:


s = set()
for i in range(0, len(abundant)):
    for j in range(i + 1, len(abundant)):
        s.add(abundant[i] + abundant[j])
        s.add(abundant[i] * 2)
print(len(s))


# In[7]:


t = 0
for i in range(1, 30000):
    if i not in s:
        t += i
t


# In[ ]:




