#!/usr/bin/env python
# coding: utf-8

# Algorithm: [Sieve in range](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html#find-primes-in-range). The idea is that in the range $[L, L + n]$ we're looking at all primes, then we increase to $[L + n, L + 2n]$, etc. This allows us to build the $b$ sequence.

# In[1]:


from typing import List, Any
import math
def segmented_sieve(l: int, r: int) -> List[Any]:
    a = math.isqrt(r)
    mark: List[bool] = [False for _ in range(a + 1)]
    primes: List[int] = []
    for i in range(2, a + 1):
        if mark[i] == False:
            primes.append(i)
            for j in range(i * i, a + 1, i):
                mark[j] = True
    isPrime = [True for _ in range(r - l + 1)]
    for i in primes:
        m = max(i * i, (l + i - 1) // i * i)
        for j in range(m, r + 1, i):
            isPrime[j - l] = False
    if l == 1:
        isPrime[0] = False
    return isPrime

segmented_sieve(101, 200)


# Note that the boolean value of a value in the result sieve is the primarility of its index added by $L$. In other words, if $Sieve[i]$ is true, then $i + L$ is prime, and false means otherwise.

# In[3]:


class Sieve:
    def __init__(self, l: int, r: int) -> None:
        self.l = l
        self.indices = segmented_sieve(l, r)

    def get_primes(self) -> List[int]:
        return [i + self.l for i, v in enumerate(self.indices) if v]

Sieve(1, 100).get_primes()


# In[9]:


# hyperparameter for the siever

n = 1_500_000
l = 10 ** 14
f_idx = []
while len(f_idx) < 10 ** 5:
    f_idx += Sieve(l, l + n).get_primes()
    l += n
f_idx[:10]


# In[11]:


f_idx = f_idx[:10 ** 5]
len(f_idx)


# In[12]:


from typing import Tuple
def fib_mod(n: int, m: int) -> Tuple[int, int]:
    if n == 0: return (0, 1)
    p = fib_mod(n // 2, m)
    c = (p[0] * (2 * p[1] - p[0])) % m 
    d = (p[0] * p[0] % m + p[1] * p[1] % m) % m 
    if n % 2 == 1: return (d, c + d)
    else: return (c, d)

t = 0
M = 1234567891011
for i in f_idx:
    p = fib_mod(i, M)
    t = (t + p[0]) % M 
t



# In[13]:


miller_rabin(M)


# In[ ]:




