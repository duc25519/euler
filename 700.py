#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[2]:


a = 1504170715041707
m = 4503599627370517


def small_miller_rabin(n: int) -> bool:
    if n < 2:
        return False
    p = [2, 3, 5, 7, 11, 13, 17, 19]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in p:
        if n == i:
            return True
        elif n % i == 0:
            return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1:
                return False
            x = y
        if y != 1:
            return False
    return True


small_miller_rabin(m)


# In[3]:


def prime_modular_inverse(a: int, m: int) -> int:
    return pow(a, m - 2, m)

prime_modular_inverse(a, m)


# In[2]:


x = 0
def euler_seq() -> int:
    global x
    x = (x + a) % m
    return x

m = 10 ** 100    
# search up until range for eulercoins
n = 10 ** 10
t = 0               
for _ in range(n):
    z = euler_seq()
    if z < m:
        m = z
        t += z
        print(z, _)
print(t)


# In[3]:


print(t)


# In[4]:


math.gcd(1504170715041707, 4503599627370517)


# In[ ]:


def small_miller_rabin(n: int) -> bool:
    if n < 2:
        return False
    p = [2, 3, 5, 7]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in p:
        if n == i:
            return True
        elif n % i == 0:
            return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1:
                return False
            x = y
        if y != 1:
            return False
    return True


l = [p for p in range(20001) if small_miller_rabin(p)]
print(len(l))

