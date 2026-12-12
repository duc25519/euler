#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# if $n \mod 10 = 0$ then $n^x$ would end with a bunch of zeros, so it doens't count
# 
# instead we focus on the other case
# 
# can we do fixed-point iteration?

# $$
# f(x) = n^x \mod 10^9
# $$
# 
# we begin with a guess of $x = n$ itself, idk

# 

# In[6]:


def f(n: int, x: int) -> int:
    return pow(n, x, 10 **9)

n = 1540
x = n
for i in range(100):
    x = f(n, x)
    print(x)


# In[7]:


def F(n: int) -> int:
    if n % 10 == 0:
        return 0

    x = n
    for i in range(100):
        x = f(n, x)
    return x

t = 0
for i in range(2, 10 ** 3 + 1):
    t += F(i)
t


# In[8]:


t = 0
for i in range(2, 10 ** 6 + 1):
    t += F(i)
t


# In[ ]:




