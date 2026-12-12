#!/usr/bin/env python
# coding: utf-8

# Algorithm: brute force?

# In[3]:


primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
# known_t_factors: list[list[int]] = []

def miller_rabin(n: int) -> bool:
    # return 0 if composite but no info, 1 if prime, and a GCD factor if found
    #n - 1 = d * 2^s
    if n < 2: return False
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

# l = [i for i in range(190) if miller_rabin(i)]
# l


# In[14]:


p = 0
i = 0

v = 10
while True:
    p += 1
    if miller_rabin(p):
        i += 1
        z = (pow(p - 1, i, p * p) + pow(p + 1, i, p * p)) % (p * p)
        if z > 10 ** v:
            print(i, p, z)
            break


# In[ ]:




