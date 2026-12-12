#!/usr/bin/env python
# coding: utf-8

# By the conditions: $p, q, r \neq 0$. WLOG Assume $p < q < r$. 
# 
# We note that $$\frac{1}{pqr} = \frac{1}{p} + \frac{1}{q} + \frac{1}{r} = \frac{qr + pr + pq}{pqr} \\~\\ \implies pq + qr + pr = 1$$
# 
# $p, q, r$ can't be all positives since the sum $pq + qr + pr$ will be larger than $1$, therefore at least one of them must be negative. However, since their product is a positive number, the other values must be one negative, one positive. Since $p < q < r$, we have $p, q < 0$ and $r > 0$
# 
# We have: $$pq + qr + pr = 1 \implies r(p + q) + pq = 1 \implies r = \frac{1 - pq}{p + q}$$

# aLet $a = -p, b = -q \implies a, b > 0 \land ab = pq \land a > b$.  We have that:
# 
# $$
# r = \frac{ab - 1}{a + b}
# $$
# 
# Since $r$ is a natural number, we have that $(a + b) \mid (ab - 1) \implies ab \equiv 1 \pmod{a + b}$, which means $a$ and $b$ are modular inverses of each other modulo $a + b$.

# We also have that $\gcd(a, b) = 1$, since if it's not $1$ then the equation $ab \equiv 1 \pmod{(a + b)}$ would have no solution. Let $ax + by = 1$

# Credits to ChatGPT: Let $m = a + b$, therefore $ab = a(m - a) \equiv -a^2 \pmod{m}$. Since $ab \equiv 1 \pmod{m}$, we have:
# 
# $$
# -a^2 \equiv 1 \pmod{m} \implies a^2 + 1 \equiv 0 \pmod{m} \implies m \mid a^2 + 1
# $$
# 
# and therefore we can find $b$ so that $a + b$ is a divisor of $a^2 + 1$

# In[1]:


import math
from typing import Tuple, List, Any, Optional
def alexanderian(a: int) -> int:
    t = a * a + 1
    b = 0
    while t % (a + b) != 0: b += 1
    assert (a * b - 1) % (a + b) == 0, "Invalid"
    r = (a * b - 1) // (a + b)
    print(a, b, r)
    return a * b * r

alexanderian(8)


# In[13]:


mouse = 0

def min_alexander(a: int) -> int:
    t = int(10 ** 100)

    v = a * a + 1
    for i in range(1, a + 1):
        if v % i == 0:
            m = v // i 
            b = m - a
            assert (a * b - 1) % (a + b) == 0, "Invalid"
            r = (a * b - 1) // (a + b)
            print(a, b, r)
            t = min(t, a * b * r)
    return t

min_alexander(5)




# Update: with the existence of OEIS, this problem aged well.
# 
# > The numbers are of the form $p(p+d)(p + \frac{p^2 + 1}{d})$ where $d \mid p^2 + 1$ for al positive integers $p$.
# 
# [OEIS](https://oeis.org/A147811)

# Converted from the Maple code:
# 
# ```maple
# A:= select(`<=`, {seq(seq(p*(p+d)*(p+(p^2+1)/d), d=numtheory:-divisors(p^2+1)), p=1..floor(N^(1/3)))}, N):
# sort(convert(A, list));
# ```

# In[13]:


from typing import Set
import math

def generate_alexandrian(N: int) -> Set[int]:
    res = set()
    for p in range(1, int(N ** (1/3)) + 1):
        t = p * p + 1
        for d in range(1, int(math.isqrt(t)) + 1):
            if t % d == 0:
                v = t // d
                val1 = p * (p + d) * (p + v)
                val2 = p * (p + v) * (p + d)  # same as val1, but harmless
                if val1 <= N:
                    res.add(val1)
                if val2 <= N:
                    res.add(val2)
    return res

N = 10 ** 6
# Example: check how many terms ≤ 100
print(len(generate_alexandrian(N)))
print(sorted(generate_alexandrian(N)))


# In[12]:


from sympy import divisors

N = 1000
result = set()

for p in range(1, int(N**(1/3)) + 1):
    for d in divisors(p**2 + 1):
        val = p * (p + d) * (p + (p**2 + 1)//d)
        if val <= N:
            result.add(val)

# Convert to sorted list
A = sorted(result)

print(A)


# 
