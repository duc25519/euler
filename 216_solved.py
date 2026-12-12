#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math, os, sys, itertools, decimal
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# In[3]:


a = int("3,317,044,064,679,887,385,961,981".replace(",", ""))
n = 5 * 10 ** 7
2*n**2 < a


# In[3]:


primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
known_t_factors: list[list[int]] = []

def miller_rabin(n: int) -> int:
    # return 0 if composite but no info, 1 if prime, and a GCD factor if found
    #n - 1 = d * 2^s
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in primes:
        if n == i: return True
        elif n % i == 0: return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1: 
                return False
            x = y
        if y != 1: return False
    return True


# In[60]:





# In[5]:


def T(n: int) -> int: return 2 * n * n - 1

def modified_gcd(n: int, m: int) -> int:
    # gcd of T(n) and m
    n %= m
    t = T(n) % m
    return math.gcd(t, m)   


info = []
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
          41]

def modified_miller_rabin(n: int) -> tuple[str, int]:
    """
    return the status code + probable factor
    ("prime" | "composite", arbinary int)
    ("multiple of" , with an int to prove)
    """

    m = T(n)

    for z in info:
        # if n % z[1] == z[0] % z[1]:
        if math.gcd(z[1], n - z[0]) > 1:
            return ("multiple of", z[1])

    d = 1
    s = 0
    for i in [2, n - 1, n + 1]:
        x = i
        while x % 2 == 0:
            x //= 2
            s += 1
        d *= x
    # print(f"s = {s}, d = {d}, m = {m}")
    for i in primes:
        if m == i:
            return ("prime", i)
        elif m % i == 0:
            info.append((n, i))
            return ("multiple of", i)
        a = i 
        x = pow(a, d, m)
        for _ in range(s):
            y = pow(x, 2, m)
            if y == 1 and x != 1 and x != m - 1:
                z = math.gcd(x - 1, m)
                info.append((n, z))
                return ("multiple of ", z)
            x = y
        if y != 1:
            return ("composite", 0)
    return ("probably prime", m)

N = 5 * 10 ** 7
prange = []
for i in range(2, N + 1):
    a = modified_miller_rabin(i)
    # print(a)
    if a[0][-5:] == "prime":
        prange.append(i)
print(info)
# print(prange)
print(len(prange))


# In[6]:


import math


def T(n: int) -> int:
    return 2 * n * n - 1


info = []
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def modified_miller_rabin(n: int) -> tuple[str, int]:
    """
    Return status code + probable factor:
    - ("prime", n)
    - ("composite", 0)
    - ("multiple of", factor)
    """

    m = T(n)

    # Check against previously found factors
    for z in info:
        if math.gcd(z[1], n - z[0]) > 1:
            return ("multiple of", z[1])

    if m < 2:
        return ("composite", 0)

    # Check small prime divisibility first
    for i in primes:
        if m == i:
            return ("prime", i)
        if m % i == 0:
            info.append((n, i))
            return ("multiple of", i)

    # Miller-Rabin Primality Test
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1

    def check_composite(a):
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            return False
        for _ in range(s - 1):
            x = pow(x, 2, m)
            if x == m - 1:
                return False
        return True

    test_bases = [2, 3, 5, 7, 11]
    for a in test_bases:
        if check_composite(a):
            return ("composite", 0)

    return ("probably prime", m)


N = 5 * 10**7
prange = []
for i in range(2, N + 1):
    if i % 2 == 0 and i > 2:
        continue  # Skip even numbers (except 2)
    result = modified_miller_rabin(i)
    if result[0][-5:] == "prime":
        prange.append(i)

print(info)
print(len(prange))


# In[ ]:




