#!/usr/bin/env python
# coding: utf-8

# In[7]:


import math
from typing import List, Literal, Optional, Tuple
class PERNG:
    def __init__(self) -> None:
        self.s0 = 290797
        self.m = 50515093

    def get(self) -> int:
        a = self.s0 
        self.s0 = pow(self.s0, 2, self.m)
        return a

    def reset(self) -> None:
        self.s0 = 290797

p = PERNG()
p.reset()
l = [p.get() for _ in range(4)]
l


# We note that the problem has the following specific form:
# 
# > Evaluate $f(p, q, k) = \text{NF}(p, q) \mod p^k$
# 
# Algorithm: We use Legendre's Formula: https://en.wikipedia.org/wiki/Legendre%27s_formula#Alternate_form
# 
# We note that $N(p, q)$ is in the form $\sum_{i=0}^q t_i p^i$ with $\forall i: t_i < p$, which means it is written in the form of a number expanded in base $p$.
# 
# Let $s_p(n)$ be the sum of the digits of $n$ in base $p$. By the definition above: we have:
# 
# $$
# s_p(N(p, q)) = \sum_{i=0}^q t_i
# $$
# 
# In order to evaluate $f(p, q, k)$, we need to evaluate $N(p, q) \mod p^k$. Note that $N(p, q)$ is already a base-$p$ expansion, so it's easy to see that:
# 
# $$
# N(p, q) \mod p^k = \sum_{i=0}^q t_i p^i \mod p^k = \sum_{i=0}^{\min(q, k - 1)} t_i p^i
# $$
# 
# Since $s_p(N(p, q))$ is also really small, we can also calculate it modulo $p^k$. This allows us to calculate the denominator $N(p, q) - s_p(N(p, q))$ modulo $p^k$. 
# 
# For the denamiator, we simply note that $\gcd(p - 1, p^k) = 1$ for all $p$, thus the modular inverse $(p-1)^{-1} \mod p^k$ is available.

# In[ ]:


# def N(p: int, q: int) -> List[int]:
#     rng = PERNG()
#     return [rng.get() % p for _ in range(q + 1)]

# def N_mod_pk(p: int, q: int, k: int) -> List[int]:
#     return N(p, min(q, k - 1))

def s_N_mod_pk(p: int, q: int, k: int) -> int:
    # evaluates the digit  
    rng = PERNG()
    rng.reset()
    t = 0
    mod = p ** k
    for _ in range(q + 1):
        t = (t + (rng.get() % p)) % mod
    return t % mod

def N_mod_pk(p: int, q: int, k: int) -> int:
    t = 0
    mod = p ** k
    q = min(q, k - 1)
    rng = PERNG()
    rng.reset()
    for i in range(q + 1):
        t = (t + (rng.get() % p) * p ** i) % mod
        # if i == k: break
    return t


def nf(p: int, q: int, k: int) -> int:
    mod = p ** k
    num = (N_mod_pk(p, q, k) - s_N_mod_pk(p, q, k)) % mod
    den = pow(p - 1, -1, p ** k)
    return num * den % mod




# In[9]:


nf(3, 10000, 20)


# In[10]:


nf(61, 10 ** 7, 10)


# In[ ]:




