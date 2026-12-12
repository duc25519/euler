#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# $69$ = nice

# Anyways algorithm: We note that if $\displaystyle{n = \prod_{i = 1}^r {p_i} ^ {a_i}}$ with $r = \omega(n)$ and $p_i$ are the prime factors of $n$ then $\displaystyle{\phi(n) = n\prod_{i=1}^r \left( 1 - \frac{1}{p_i}\right)}$ and 
# $$
# 	\frac{n}{\phi(n)} = \frac{1}{\displaystyle{\prod_{i=1}^r \left( 1 - \frac{1}{p_i}\right)}} \\\\
# 	\Rightarrow \argmax_{n \in \mathbb{N}_a}\frac{n}{\phi \left( n\right) } 
# 	= \argmin_{n \in \mathbb{N}_a}\prod ^{r}_{i=1}\left( 1-\dfrac{1}{p_{i}}\right) 
# $$
# 
# where $\mathbb{N}_a$ is the set of integers $\{1, 2, \dots, a\}$
# 
# Now we note that since all primes are larger than $1,  \displaystyle{0 \leq 1 - \frac{1}{p_i} \leq 1}$, and smaller primes make the product smaller (since $\displaystyle{1 - \frac{1}{p_i}}$ becomes smaller too)

# In other words, we will use the greedy algorithm multiplying consecutive primes starting from $2$, make sure it's bounded below $a$, so our solution is:
# 
# $$
# \argmax_{n \in \mathbb{N}_a}\frac{n}{\phi \left( n\right) } 
# 	= \argmin_{n \in \mathbb{N}_a}\prod ^{r}_{i=1}\left( 1-\dfrac{1}{p_{i}}\right) = \max_{n\# \leq a} n\# 
# $$
# 
# so we find that max value $n\#$ by start multiplying primes

# In[6]:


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


# In[10]:


# multiplying primes
t = 1
i = 2
while t < 10 ** 6:
    if small_miller_rabin(i):
        if t * i < 10 ** 6:
            t *= i
        else:
            break
    i += 1
t


# In[ ]:




