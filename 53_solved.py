#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: Python is invincible, so you can just use `math.comb` to calculate the value and compare it to $10^6$

# In[2]:


a = 0
for n in range(1, 101):
    # r is bounded by n
    for r in range(1, n + 1):
        if math.comb(n, r) > 10 ** 6:
            a += 1
print(a)


# Alternative: we compare logarithms, for other languages like `C++` which doesn't have big numbers, which is always an indicator of an extremely lame language
# 
# Like for what the fucking stupid shit the `C++` devs are cooking can't they just make a goddamn `bigint` class

# Anyways in essence, we note that: 
# 
# $$
# \log_{10} \left(\begin{matrix} n \\ r \end{matrix}\right) = \log_{10} \left.\frac{n!}{r! (n - r)!}\right. = \log_{10} {n!} - \log_{10} {r!} - \log_{10}{(n - r)!} 
# $$
# 
# So you can calculate a table of logs of $n!$, using the formula $$\displaystyle{log_{10}{N!} = \sum_{i = 1}^N{log_{10} i} = \sum_{i = 1}^{N - 1}{log_{10} i} + \log_{10} N = \log_{10} (N - 1)! + \log_{10}{N}}$$

# In[4]:


logs = [0.0, 0.0]
for i in range(2, 101):
    logs.append(math.log10(i) + logs[-1])

t = 0
for n in range(1, 101):
    for r in range(1, n + 1):
        if logs[n] - logs[r] - logs[n - r] >= 6:
            t += 1
t


# In[ ]:




