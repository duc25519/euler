#!/usr/bin/env python
# coding: utf-8

# In[1]:


from sympy import sieve

sieve._reset()
sieve.extend(2026)
l = sieve._list

len(l)


# "not that large" - duc said, before inventing an O(inf) algorithm

# In[6]:


t = 0
for (i, v) in enumerate(l):
    t += v
    if t > 2026:
        print(i + 1)
        break


# So the sum of the first 34 primes is enough.

# In[7]:


primes = list(l)
sum(primes)


# In[ ]:




