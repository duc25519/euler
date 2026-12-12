#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# The problem is one that finds 
# 
# $$
# \text{PSR}(n) = \max_{\substack{d \leq \sqrt{n} \\ d | n}} d
# $$

# First, we find the primes

# In[2]:


primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
# known_t_factors: list[list[int]] = []

def miller_rabin(n: int) -> int:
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

l = [i for i in range(190) if miller_rabin(i)]
l[:10]


# We reduce the problem. Note that our particular number $p$ is of the form 
# 
# $$
# p = \prod_{p_1}^n p_i
# $$
# 
# with $p_i$ being primes. Therefore, if $d | p$, then $d = \prod_{i=1}^q p_{x_i}$
# 
# Thus our problem is to find the set of primes $p_{x_1}, p_{x_2}, \dots, p_{x_q}$ 

# In[3]:


import numpy as np
w = np.log(l)
n = len(w)
s_w = np.float64(np.sum(w))
print(w)
print(s_w)


# Constant we will search for:

# In[4]:


L = s_w / 2
L


# What if we shuffle for fun?
# 

# In[5]:


import numpy as np 
# np.random.shuffle(w)
half_len = len(w) // 2
A = w[:half_len]
B = w[half_len:]
X = l[:half_len]
Y = l[half_len:]
print(len(A), len(B))
print(len(X), len(Y))


# In[6]:


2 ** 21


# In[ ]:





# In[7]:


import numpy as np 
from typing import List, Tuple
la: List[Tuple[np.float64, int]] = []
lb: List[Tuple[np.float64, int]] = []
# we're using 
A = np.array(A)
B = np.array(B)
for i in range(1, 2 ** half_len):
    # mask
    mask = bin(i)[2:].zfill(half_len)
    mask_int = [int(i) for i in mask]
    sa = np.dot(A, mask_int)
    sb = np.dot(B, mask_int)
    la.append((sa, i))
    lb.append((sb, i))
    if i % 10000 == 0:
        print(f"Iteration {i}")
print(len(la))


# In[8]:


la.sort(key = lambda x: x[0])
lb.sort(key = lambda x: x[0])
print(la[:10])
print(lb[:10])


# In[9]:


from bisect import bisect_left

t = float("inf")
rv, rm, rc, rd = 0, 0, 0, 0
for i in la:
    v, m = i[0], i[1]
    if v <= L:
        d = L - v
        # binary search for d, note that bisect_left returns smallest value >= d
        idx = bisect_left(lb, d, key=lambda x: x[0])
        idx -= 1
        c, d = lb[idx]
        e = v + c
        if L - e <= t:
            print(f"Masks {m} and {d}, values {v} + {c} = {e}")
            rv, rm, rc, rd = v, m, c, d
            print(f"Error: {L - e}")
            t = L - e


# In[10]:


mask = [int(i) for i in bin(rm)[2:].zfill(half_len)]
print(mask)
z = [i for i, j in zip(X, mask) if j]


mask = [int(i) for i in bin(rd)[2:].zfill(half_len)]
print(mask)
h = [i for i, j in zip(Y, mask) if j]

print(z, h)


# In[11]:


t = 1
q = 1
for i in l:
    t *= i
for i in z + h:
    q *= i 
print(t, q*q)


# In[12]:


q % (10 ** 16)

