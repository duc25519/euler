#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import decimal


# Algorithm: this problem exists to show how stupidly powerful `decimal` is

# Note that you need more digits due to precision bs

# In[2]:


decimal.getcontext().prec = 200
v = str(decimal.Decimal(2).sqrt())
# print(len(str(v)))
len(v)


# In[3]:


print(v)
print(len(v))
sum([int(i) for i in v.replace(".", "")[:100]])


# Now we just do the same for the rest of them!

# In[4]:


v = str(decimal.Decimal(4).sqrt())
v


# In[5]:


def is_square(n: int) -> int:
    a = math.isqrt(n)
    return a if a * a == n else -1


# In[6]:


t = 0
for i in range(101):
    if is_square(i) == -1:
        v = str(decimal.Decimal(i).sqrt())
        t += sum([int(i) for i in v.replace(".", "")[:100]])
t

