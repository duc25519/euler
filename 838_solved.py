#!/usr/bin/env python
# coding: utf-8

# In[17]:


import math
import numpy as np


# In[18]:


def small_miller_rabin(n: int) -> bool:
    p = [2, 3, 5, 7, 11, 13, 17]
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


# In[19]:


n = 10 ** 6
l = [True for i in range(n + 1)]
for i in range(2, math.isqrt(n) + 1):
    if l[i]:
        for j in range(i * i, n + 1, i):
            l[j] = False
l[0] = False
l[1] = False
m = [i for i in range(n + 1) if l[i]]
print(len(m))


# In[20]:


def product_coprime_number(l: list[int], n: int) -> bool:
    for i in l:
        if math.gcd(i, n) > 1:
            return False
    return True

def smallest_prime_factor(n: int) -> int:
    global m
    global l
    # if l[n]: return n
    for i in range(2, n+1):
        if n % i == 0:
            return i

print(smallest_prime_factor(4 ** 5))


# In[21]:


print(m[:100])


# In[22]:


n = 2800

t = set()
for i in range(3, n + 1, 10):
    if product_coprime_number(t, i):
        a = smallest_prime_factor(i)
        print(i, a)
        t.add(a)

# clean that out
t = sorted(list(set(t)))
print(t)
print(sum([math.log(i) for i in t]))


# In[23]:


math.exp(718.402865277639 - 715.019337)


# In[ ]:




