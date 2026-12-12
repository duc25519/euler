#!/usr/bin/env python
# coding: utf-8

# So in this problem, we want to factor a binomial coefficient. Of course we can't do it the usual way.

# Instead of doing it intedned, we use Legendre's formula. Recall the formula for a binomial coefficient:
# 
# $$
# \binom{n}{k} = \frac{n!}{k!(n - k)!}
# $$

# For any prime $p$, we define a value $v_p(n)$ as the largest integer $a$ such that $p^a | n!$. We can then calculate the corresponding value for $n, k$, call it $f_p(n, k)$:
# 
# $$
# f_p(n, k) = v_p(n) - v_p(k) - v_p(n - k)
# $$

# We can calculate $v_p(n)$ via Legendre's formula.

# In[1]:


def v(p: int, n: int) -> int:
    t = 1
    z = 0
    while t <= n:
        t *= p
        z += n // t
    return z

v(2, 100)



# In[2]:


def f(p: int, n: int, k: int) -> int:
    return v(p, n) - v(p, k) - v(p, n - k)


# Any prime factor of the value $\binom{20000000}{15000000}$ would be bounded by $20000000$, so we only needed to search the primes up until there. Then, we calculate the multiplitcity of the $p$, then we add into the result.

# In[3]:


import math

n = 2 * 10 ** 7
l = [True for i in range(n + 1)]
l[0] = False
l[1] = False
for i in range(2, math.isqrt(n + 3) + 3):
    if l[i]:
        for j in range(i * i, n + 1, i):
            l[j] = False
m = []
for i in range(len(l)):
    if l[i] == True:
        m.append(i)

m[:10]



# In[4]:


len(m)


# Now we implement the summatory function
# 
# 

# In[5]:


result = 0
d = {}
n = 10
k = 3
for i in m:
    d[i] = f(i, n, k)
sum(i * d[i] for i in d)


# In[6]:


result = 0
d = {}
n = 2 * 10 ** 7
k = 15 * 10 ** 6
for i in m:
    d[i] = f(i, n, k)
sum(i * d[i] for i in d)


# In[ ]:




