#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
import sys

epsilon = math.sqrt(sys.float_info.epsilon)
epsilon


# In[10]:


from typing import Any, Callable

def g_max_root(n: int) -> float:
    g: Callable[[float], float] = lambda x: math.pow(x, 3) - math.pow(x, 2) * (2 ** n) + n
    g_d: Callable[[float], float] = lambda x: math.pow(x, 2) * 3 - x * (2 ** (n + 1))

    v = 20
    x = 10
    for _ in range(v):
        x = x - g(x) / g_d(x)
    return x

g_max_root(2)


# In[11]:


for i in range(1, 31):
    print(i, g_max_root(i))


# In[15]:


from sympy import nsolve, Symbol

x = Symbol("x")

for n in range(1, 31):
    print(n, nsolve(x ** 3 - (2 ** n) * (x ** 2) + n, x))


# In[9]:


def g_max_root_alt(n: int) -> float:
    a = 1
    b = -math.pow(2, n)
    c = 0
    d = n
    d0 = b * b - a * c * 3
    d1 = math.pow(b, 3) * 2 - a * b * c * 9 + math.pow(a, 2) * d * 27
    print(d0, d1)
    g = (d1 + math.sqrt(math.pow(d1, 2) - math.pow(d0, 3) * 4)) / 2
    print(g)
    C = math.pow(g, 1/3)
    return (-1 / (3 * a)) * (b + C + d0 / C)

g_max_root_alt(2)


# In[ ]:




