#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
import numpy as np


# In[30]:


def is_prime(n: int) -> 0:
    if n < 1: return False
    elif 2 <= n <= 3: return True
    else:
        if n % 2 == 0 or n % 3 == 0: return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True
l = [i for i in range(5, 1000) if is_prime(i)]
l


# In[35]:


def factorial_modulo(n: int, p: int) -> int:
    t = 1
    for i in range(1, n + 1):
        t = (t * i) % p
    return t % p

def prime_modular_inverse(n: int, p: int) -> int:
    return pow(n, p - 2, p)


# In[34]:


# for p in l:
#     a = math.factorial(p - 1) % p
#     print(p, a, a == p - 1)
print(all([math.factorial(p - 3) % p == (p - 1) // 2 for p in l]))


# In[42]:


for p in l:
    print(p, factorial_modulo(p - 5, p))


# In[51]:


def S(p: int) -> int:
    p1 =  - 1
    p2 = 1
    p3 = (p - 1) // 2
    p4 = p3 * prime_modular_inverse(p - 3, p) % p
    p5 = p4 * prime_modular_inverse(p - 4, p) % p
    # print(p1, p2, p3, p4, p5)
    return (p1 + p2 + p3 + p4 + p5) % p

S(7)


# In[52]:


t = 0
for p in l:
    if p <= 100:
        t += S(p)
print(t)    


# In[61]:


def small_miller_rabin(n: int) -> bool:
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


small_miller_rabin(10 ** 9 + 7)


# In[64]:


t = 0
for i in range(6, 10 ** 8, 6):
    if small_miller_rabin(i - 1):
        t += S(i - 1)
    if small_miller_rabin(i + 1):
        t += S(i + 1)
print(t)



# In[ ]:




