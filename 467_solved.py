#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: SCS from https://www.youtube.com/watch?v=JkjQNJSxXN0

# In[14]:


def digital_root(n: int) -> int:
    if n == 0: return 0
    return 9 if n % 9 == 0 else n % 9


# In[9]:


def small_miller_rabin(n: int) -> bool:
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for p in primes:
        if n == p: return True
        elif n > p and n % p == 0: return False
        else:
            x = pow(p, d, n)
            y = 0
            for _ in range(s):
                y = pow(x, 2, n)
                if y == 1 and x != 1 and x != n - 1: return False
                x = y
            if y != 1: return False
    return True

small_miller_rabin(10 ** 1 + 7)






# In[20]:


"e" < "ab"


# In[21]:


from functools import cache

def scs(s: str, x: str) -> str:
    n, m = len(s), len(x)
    p: list[str] = [x[j:] for j in range(m)] + [""]
    c: list[str] = []
    for i in reversed(range(n)):
        c = ["" for i in range(m)]
        c.append(s[i:])
        for j in reversed(range(m)):
            if s[i] == x[j]:
                c[j] = s[i] + p[j + 1]
            else:
                r1 = s[i] + p[j]
                r2 = x[j] + c[j + 1]
                if len(r1) < len(r2) or (len(r1) == len(r2) and r1 < r2):
                    c[j] = r1
                else:
                    c[j] = r2
        p = c
    return c[0]

scs("ab", "e")


# In[10]:


p_d = []
c_d = []

t = 1
while True:
    t += 1
    if small_miller_rabin(t) and len(p_d) < 10 ** 4: p_d.append(t)
    elif len(c_d) < 10 ** 4: c_d.append(t)
    if len(p_d) == 10 ** 4 and len(c_d) == 10 ** 4: break


# In[15]:


p_d = [digital_root(i) for i in p_d]
c_d = [digital_root(i) for i in c_d]


# In[17]:


p_d[:10]


# In[24]:


def f(n: int) -> int:
    p_d = []
    c_d = []
    t = 1
    while True:
        t += 1
        if small_miller_rabin(t) and len(p_d) < n: p_d.append(t)
        elif len(c_d) < n: c_d.append(t)
        if len(p_d) == n and len(c_d) == n: break

    p_d = [digital_root(i) for i in p_d]
    c_d = [digital_root(i) for i in c_d]

    s = "".join(str(i) for i in p_d)
    x = "".join(str(i) for i in c_d)
    return int(scs(s, x))

f(100) % (10 ** 9 + 7)


# In[25]:


def f_mod(n: int, m: int) -> int:
    p_d = []
    c_d = []
    t = 1
    while True:
        t += 1
        if small_miller_rabin(t) and len(p_d) < n: p_d.append(t)
        elif len(c_d) < n: c_d.append(t)
        if len(p_d) == n and len(c_d) == n: break

    p_d = [digital_root(i) for i in p_d]
    c_d = [digital_root(i) for i in c_d]

    s = "".join(str(i) for i in p_d)
    x = "".join(str(i) for i in c_d)

    r = scs(s, x)
    t = 0

    for c in r:
        t = (t * 10 + int(c)) % m
    return t % m

f_mod(100, 10 ** 9 + 7)



# In[26]:


f_mod(10 ** 4, 10 ** 9 + 7)


# In[ ]:




