#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math, os, sys, itertools
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import decimal
import mpmath as mp


# In[2]:


mp.mp.dps = 30
print(mp.mp)


# In[3]:


type(float(23))


# In[4]:


from typing import Callable

epsilon: mp.ctx_mp_python.mpf = mp.power(10, -16)
def derivative(f: Callable[[mp.ctx_mp_python.mpf], mp.ctx_mp_python.mpf], x: mp.ctx_mp_python.mpf) -> mp.ctx_mp_python.mpf:
    return mp.ctx_mp_python.mpf(mp.ctx_mp_python.mpf(f(x + epsilon) - f(x - epsilon)) / mp.ctx_mp_python.mpf(epsilon * 2))


# In[5]:


def newton_method(f: Callable[[mp.ctx_mp_python.mpf], mp.ctx_mp_python.mpf], a: mp.ctx_mp_python.mpf, x0: mp.ctx_mp_python.mpf) -> mp.ctx_mp_python.mpf:
    x: mp.ctx_mp_python.mpf = x0
    for _ in range(10 ** 4):
        x = x - (f(x) - a) / derivative(f, x)
        print(x, f(x))
        if math.isclose(f(x), a):
            return x
    return x


# In[6]:


def arithmetic_geometric_sum(a: mp.ctx_mp_python.mpf, d: mp.ctx_mp_python.mpf, b: mp.ctx_mp_python.mpf, r: mp.ctx_mp_python.mpf, n: int) -> mp.ctx_mp_python.mpf:
    return (a*b - (a + n*d) * b * mp.power(r, n)) / (1 - r) + (d * b * r * (1 - pow(r, n))) / (pow(1 - r, 2))


# In[7]:


def s(r: mp.ctx_mp_python.mpf) -> mp.ctx_mp_python.mpf:
    t = mp.ctx_mp_python.mpf(0)
    a = mp.ctx_mp_python.mpf(1)
    for k in range(1, 5001):
        t += (900 - 3 * k) * a
        a *= r
    return t


# In[8]:


def S(r: mp.ctx_mp_python.mpf) -> mp.ctx_mp_python.mpf:
    return arithmetic_geometric_sum(897, -3, 1, r, 5000)


S(1 - 0.0001)


# In[ ]:


def arithmetic_geometric_sum(a, d, b, r, n):
    r_n = mp.power(r, n)
    one_minus_r = mp.mpf(1) - r
    return (
        (a * b - (a + n * d) * b * r_n) / one_minus_r
        + (d * b * r * (1 - r_n)) / (one_minus_r**2)
    )


# really small
def S(r: mp.ctx_mp_python.mpf) -> mp.ctx_mp_python.mpf:
    return arithmetic_geometric_sum(897, -3, 1, r, 5000)


prec = mp.power(10, -16)


def bisection_method(
    f: Callable[[mp.ctx_mp_python.mpf], mp.ctx_mp_python.mpf],
    l: mp.ctx_mp_python.mpf, r: mp.ctx_mp_python.mpf, a: mp.ctx_mp_python.mpf,
) -> mp.ctx_mp_python.mpf:
    for _ in range(10 **6):
        c = mp.ctx_mp_python.mpf(l + r) / 2.0
        z = f(c)
        if mp.fabs(mp.fsub(z, a)) < prec:
            print(c, z)
            return c
        # monotone decreasing
        if z < a:
            l = c
        else:
            r = c

    # If the loop exits without finding the desired value, return the midpoint
    return (l + r) / 2


f = bisection_method(s, mp.mpf(0.00000001), mp.mpf(2), mp.mpf(-6 * 10**11))
print(f"Result: {f}")


# In[19]:


s(f)


# In[1]:


def average(l: list[float]) -> float:
    t = 0
    for i in l: t += i
    return t / len(l)

if __name__ == "__main__":
    l = [2.5, -1.4, -7.2, -11.7, -13.5, -13.5, -14.9, -15.2, -14.0, -9.7, -2.6, 2.1]
    a = average(l)
    print(a)
    print("Hoàng Minh Đức") # name
    print("105541452") # id
    print("")


# In[ ]:




