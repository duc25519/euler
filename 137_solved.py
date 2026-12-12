#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math, decimal, os
import numpy as np


# Using generating functions: we have $$A_F(x) = \frac{x}{1 - x - x^2}$$ and now we want to find inputs $x$ so that $A_F(x)$ is an integer. Let $A_F(x) = n$: 
# 
# $$
# \frac{x}{1 - x - x^2} = n \\
# \Rightarrow x = n - nx - nx^2 \\
# \Rightarrow -nx^2 - (n + 1)x + n = 0\\
# $$
# 
# Since this is a quadratic equation, we'll solve it via the formula. First, we identify $\Delta$:
# 
# $$
# \Delta = (n + 1)^2 - 4 * (-n) * n = 5n^2 + 2n + 1 \Rightarrow (2n)^2 < \Delta < (3n)^2
# $$
# 
# Now, for the question to have integer solutions, $\sqrt{\Delta}$ must be an integer. Since it's bounded between $2n$ and $3n$, let's define $\sqrt{\Delta} = 2n + k \dots$

# Anyways, now we calculate a first few values of $n, k$

# In[2]:


def is_square(n: int) -> int:
    a = math.isqrt(n)
    return a if a * a == n else -1

k_array = []

for i in range(2, 74049690 + 1):
    z = 5*i*i + 2*i + 1
    p = is_square(z)
    if p >= 0:
        print(f"n = {i}, sqrt(5n^2 + 2n + 1) = {p}, k = {p - 2 * i}")
        k_array.append(p - 2 * i)


# All the computed $k$ 's were squares... Since they're squares, let's analyze their square roots!

# In[3]:


print(k_array)
print([math.isqrt(i) for i in k_array])


# A Fibonacci index 
# 
# Those values seem to be Fibonacci numbers, so let's see their Fibonacci index! The Fibonacci index of a number $m$ is the first number $n$ such that $F_n = m$.

# In[4]:


def fibonacci_index(n: int) -> int:
    l = [1, 1]
    while l[-1] != n:
        l.append(l[-1] + l[-2])
        if l[-1] > n: return -1
        elif l[-1] == n: return len(l)

v = [is_square(i) for i in k_array]        
x = [fibonacci_index(is_square(i)) for i in k_array]
print(v, len(v))
print(x, len(x))


# In[5]:


def fib(n: int) -> int:
    if n <= 2: return 1
    else:
        l = [1, 1]
        for _ in range(n - 2):
            l.append(l[-1] + l[-2])
        return l[-1]
for i in range(10):
    print(i, fib(i))


# In[6]:


fib(29) ** 2


# In[7]:


q = 15
k = fib(2 * q - 1) ** 2
d = (1 - 2 * k) ** 2 - 1 * (1 - k*k)
r = 2*k - 1 + is_square(d)
print(r)


# In[ ]:




