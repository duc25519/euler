#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[2]:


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


# In[3]:


def B(n: int) -> int:
    t = 1
    for i in range(n + 1):
        t *= math.comb(n, i)
    return t

def B_cp(n: int) -> int:
    t =  pow(math.factorial(n), n + 1)
    for i in range(n + 1):
        t //= math.factorial(i) ** 2
    return t

z = 12
B_cp(z) == B(z)


# In[4]:


v = [{j: 0 for j in l}]
n = 20000
for i in range(1, n + 1):
    d = v[-1].copy()
    m = i
    for j in l:
        while m % j == 0:
            m //= j
            d[j] += 1
        if m == 1:
            break            
    v.append(d)
v[2]


# In[5]:


u = [{j: 0 for j in l}]
for i in range(1, len(v)):
    d = u[-1].copy()
    for j in v[i]:
        d[j] += v[i][j]
    u.append(d)
print(u[2])


# In[6]:


# a lot of unnecessary zeros...

def filter_zero(d: dict[int, int]) -> dict[int, int]:
    return {i: d[i] for i in d if d[i] != 0}

v = [filter_zero(i) for i in v]
u = [filter_zero(i) for i in u]


# In[7]:


v[20000]


# In[8]:


def D(n: int) -> int:
    global v
    global u
    d = {i: v[n][i] * (n + 1) for i in v[n]}
    # for i in range(n + 1):
    #     for j in v[i]:
    #         d[j] -= 2 * v[i][j]

    for i in u[n]:
        d[i] -= 2 * u[n][i] 

    # print
    # z = {i: d[i] for i in d if d[i] != 0}
    # print(z)
    t = 1
    for i in d:
        t *= (i ** (d[i] + 1) - 1) // (i - 1)
    return t

D(5)



# In[9]:


mod = 10 ** 9 + 7

def mod_inverse(n: int, p: int) -> int:
    return pow(n, p - 2, p)


def D_mod(n: int) -> int:
    global v
    global u
    global mod
    d = {i: v[n][i] * (n + 1) for i in v[n]}
    # for i in range(n + 1):
    #     for j in v[i]:
    #         d[j] -= 2 * v[i][j]

    for i in u[n]:
        d[i] -= 2 * u[n][i]

    # print
    # z = {i: d[i] for i in d if d[i] != 0}
    # print(z)
    t = 1
    for i in d:
        # t *= (i ** (d[i] + 1) - 1) // (i - 1)
        c = pow(i, d[i] + 1, mod) - 1
        t *= (c * mod_inverse(i - 1, mod))
    return t % mod

D_mod(6)


# In[10]:


def S(n: int) -> int:
    t = 0
    m = 10 ** 9 + 7
    for k in range(1, n + 1):
        t = (t + D_mod(k)) % m
    return t % m

S(20000)


# Improved algorithm?
# 

# We first need to look back on how we evaluate the Binomial Coefficient, its prime factorization. But first, we need to talk about how we factorize a factorial first.

# We are factoring factorials by factoring numbers on the go and add it to the result. This is really wasteful, because factoring each individual number is hard.
# 

# So instead, what we're doing is we're using Legendre's Algorithm for the numbers. Small ones at least

# 
