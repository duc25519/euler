#!/usr/bin/env python
# coding: utf-8

# In[16]:


import math


# For this problem, we need to identify $$\binom{10^{18}}{10^9} \mod p$$ for an aribtary prime $p$ in that range $[1001, 4999]$ using [Lucas's theorem](https://en.wikipedia.org/wiki/Lucas%27s_theorem#Statement)

# First we need to write a number $m$ in base $p$

# In[14]:


def expand_base(n: int, p: int) -> list[int]:
    # z should be the length of the corresponding expansion for Lucas
    l = []
    while n > 0:
        l.append(n % p)
        n //= p
    v =  l[::-1]
    return v

expand_base(10 ** 9 + 7, 100)


# We generate the set of factorials from $0$ to $5000$, and use it for modulos via bigint-mod-smallint scenario.
# \

# In[12]:


import functools

@functools.cache
def fac(n: int) -> int:
    return 1 if n < 2 else n * fac(n - 1)

for i in range(0, 5001, 100):
    # store fac in memory basically
    dummy = fac(i)


# In[13]:


def factorial_mod(n: int, p: int) -> int:
    return fac(n) % p

def factorial_mod_inverse(n: int, p: int) -> int:
    return pow(fac(n), -1, p)

factorial_mod_inverse(6, 7)


# We evaluate $\binom{m}{n} \mod p$ via the formula: $$\binom{m}{n} = \frac{m!}{n!(m - n)!}$$ and treat the divisions as multiplying by modular inverses.

# In[18]:


def binomial_coefficient_mod(m: int, n: int, p: int) -> int:
    v = expand_base(m, p)
    z = expand_base(n, p)
    while len(v) < len(z):
        v = [0] + v
    while len(z) < len(v):
        z = [0] + z

    t = 1
    for x, y in zip(v, z):
        if x < y: 
            t = 0
            break
        t = (t * factorial_mod(x, p)) % p
        t = (t * factorial_mod_inverse(y, p)) % p
        t = (t * factorial_mod_inverse(x - y, p)) % p
    return t

math.comb(1124, 14) % (419) == binomial_coefficient_mod(1124, 14, 419)


# ok so we just take this function to steal primes

# In[20]:


def small_miller_rabin(n: int) -> bool:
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


primes = [i for i in range(1000, 5000) if small_miller_rabin(i)]
print(primes, len(primes))


# In[21]:


a = 2084212
b = 41
for i in primes:
    if math.comb(a, b) % i != binomial_coefficient_mod(a, b, i):
        print(i)
        break


# ok so our binomial mod function is probably legit
# let's construct the big mod 

# In[22]:


p_mod = {i: binomial_coefficient_mod(10 ** 18, 10 ** 9, i) for i in primes}


# In[23]:


list(p_mod.values()).count(0)


# We implement the Chinese Remainder Theorem

# In[24]:


def crt(a: list[int], m: list[int]) -> tuple[int, int]:
    # product of all numbers
    t = 1
    for i in m: t *= i

    M = [t // i for i in m]
    N = [pow(M[i], -1, m[i]) for i in range(len(m))]

    v = 0
    for i in range(len(m)):
        v = (v + a[i] * M[i] * N[i]) % t

    return (v, t)

crt([2, 3, 2], [3, 5, 7])




# In[25]:


import itertools
t = 0

# def modular_inverse(a: int, p: int) -> int:
#     return pow(a % p, p - 2, p)

for i in itertools.combinations(primes, 3):
    p, q, r = i[0], i[1], i[2]
    # CHINESE
    t += crt([p_mod[p], p_mod[q], p_mod[r]], [p, q, r])[0]

print(t)


# In[ ]:




