#!/usr/bin/env python
# coding: utf-8

# In[3]:


import math


# In[3]:


from sympy import isprime, factorint

def legendre(n: int, p: int) -> int:
    t = 0
    while n > 0:
        n //= p
        t += n
    return t

legendre(10, 2)


# In[12]:


def legendre_advanced(n: int, a: int) -> int:
    if isprime(a):
        return legendre(n, a)
    d: dict[int, int] = factorint(a)

    t = 10 ** 100
    for k, v in d.items():
        l = legendre(n, k)
        print(k, v, l)
        t = min(t, l // v)
    return t

legendre_advanced(100, 10)



# In[13]:


def R(n: int) -> int:
    t = 0
    for i in range(2, n + 1):
        t += legendre_advanced(n, i)
    return t

R(10)


# In[ ]:




