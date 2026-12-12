#!/usr/bin/env python
# coding: utf-8

# In[1]:


def streak(n: int) -> int:
    a = n - 1
    k = 0
    while True:
        k += 1
        if (n + k) % (k + 1) != 0:
            return k

streak(13)


# In[2]:


for i in range(2, 100):
    print(i, streak(i))


# In[3]:


def streak_investigate(n: int) -> int:
    k = 0
    while 1:
        k += 1
        if (n + k) % (k + 1) != 0:
            return k
        print(k, n + k, k + 1, (n + k) // (k + 1))
streak_investigate(55)


# Algorithm: Consider a number $n$ with $\text{streak}(n) = s$ for some $s$. That means for $k = 0, 1, \dots, s - 1$; we have that $(n + k) \vdots (k + 1)$, or more specifically:
# 
# $$
# n \vdots 1 \\
# n + 1 \vdots 2 \implies n \equiv 1 \pmod 2 \\
# n + 2 \vdots 3 \implies n \equiv 1 \pmod 3 \\
# \vdots \\
# n + (s - 1) \vdots s \implies n \equiv 1 \pmod s
# $$
# 
# So in other words, the streak $s$ of a number $n$ is the largest number $k$ such that $\forall 2 \leq i \leq s: n \equiv 1 \pmod i$.
# 
# Which means we can solve this with Chinese Remainder Theorem!
# 
# First, we verify our re-definition of $\text{streak}(n)$:

# In[4]:


def streak2(n: int) -> int:
    i = 1
    while True:
        i += 1
        if n % i != 1:
            return i - 1
print(streak2(13))
print(streak2(120))


# Valid, let's go!

# In[5]:


from sympy.ntheory.modular import crt

crt([2, 3, 4, 5, 6, 7, 8], [1, 1, 1, 1, 1, 1, 1])


# In[6]:


streak(421)


# In[3]:


def count_mod_helper(a: int, b: int, N: int) -> int:
    # count the number of integers v such as 1 < v < N and v equiv a pmod b
    l = 1 - a
    r =  N - a
    # l < bx < r
    l += (b - l % b)
    r -= (b if r % b == 0 else r%b)
    return (r - l) // b + 1

count_mod_helper(1, 2, 100)


# In[6]:


from math import isclose, ceil, floor
from sympy.ntheory.modular import crt
def P(s: int, N: int) -> int:
    x = list(range(2, s + 1))
    y = [1 for _ in x]

    # if streak(n) = s, then n % (s + 1) != 1

    a, b = crt(x, y)
    c, d = crt(x + [s + 1], y + [1])

    g = count_mod_helper(a, b, N)
    h = count_mod_helper(c, d, N)

    return g - h

P(3, 14)



# In[7]:


P(6, 10 ** 6)


# In[9]:


def P_manual(s: int, N: int):
    t = 0
    for i in range(2, N):
        if streak(i) == s:
            t += 1
            print(i)
    return t

P_manual(6, 10 ** 6)


# In[12]:


streak_investigate(1681)


# So we need to exclude entries that has $n \mod (s + 1) == 1$

# In[8]:


def count_mod_helper(a: int, b: int, N: int) -> int:
    # count the number of integers v such as 1 < v < N and v equiv a pmod b
    l = 1 - a
    r =  N - a
    # l < bx < r
    l += (b - l % b)
    r -= (b if r % b == 0 else r%b)
    return (r - l) // b + 1

from math import isclose, ceil, floor
from sympy.ntheory.modular import crt
def P(s: int, N: int) -> int:
    x = list(range(2, s + 1))
    y = [1 for _ in x]

    # if streak(n) = s, then n % (s + 1) != 1

    a, b = crt(x, y)
    c, d = crt(x + [s + 1], y + [1])

    g = count_mod_helper(a, b, N)
    h = count_mod_helper(c, d, N)

    return g - h

P(3, 14)



# In[10]:


t = 0
for i in range(1, 32):    
    z = P(i, 4 ** i)
    print(i, z)
    t += z
t


# In[ ]:




