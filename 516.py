#!/usr/bin/env python
# coding: utf-8

# I may not be smart, but I have an idea

# In[1]:


import math

math.log2(10 ** 12)


# Which means $2^{40} > 10^{12}$.

# In[2]:


hammings = set()
for a in range(40):
    for b in range(40):
        for c in range(40):
            z: int = (2 ** a) * (3 ** b) * (5 ** c)
            if z < 10 ** 12:
                hammings.add(z)
len(hammings)



# In[3]:


from sympy.ntheory import isprime
for i in hammings:
    if isprime(i + 1):
        print(i)


# In[ ]:




