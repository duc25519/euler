#!/usr/bin/env python
# coding: utf-8

# Let $G(n) = \sum_{j=1}^n \sum_{i=1}^j \gcd(i, j)$
# 
# We note that if we have a matrix $M_{ij} = \gcd(i, j)$, then the double sum $G(n)$ is the upper right triangular sum (sum of elements in the upper right triangle). Furthermore we have $M_{ij} = M_{ji}$, so the sum is equal to that of the lower left triangular sum.
# 
# We also note that the sum of those two sums is the sum of all elements in the matrix, plus the sum of the diagonal the diagonal $M_{ii} = i$. Therefore: 
# 
# $$
# G(n) + G(n) = \sum_{i = 1}^n \sum_{j = 1}^n M_{ij} + \sum_{i = 1}^n M_{ii}
# $$
# 
# But $M_{ii} = \gcd(i, i) = i$, therefore:
# 
# $$
# 2G(n) = \sum_{i = 1}^n \sum_{j = 1}^n \gcd(i, j) + \frac{n(n + 1)}{2}
# $$
# 
# The double sum $S(n) = \sum_{i = 1}^n \sum_{j = 1}^n \gcd(i, j)$ can be simplified to $S(n) = \sum_{l = 1}^n \left\lfloor \frac{n}{l} \right\rfloor^2 \phi(l)$, where $\phi(l)$ is the Euler's totient function. (ref https://codeforces.com/blog/entry/54150). We have $2G(n) = S(n) + \frac{n(n + 1)}{2}$, so $G(n) = \frac{S(n) + \frac{n(n + 1)}{2}}{2}$. 
# 
# So now, we need a way to evaluate $S(n)$...

# First we evaluate the matrix idea:

# In[5]:


import math
def G(n: int) -> int:
    t = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            t += math.gcd(i, j)   
    return t

def G_m(n: int) -> int:
    t=  0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            t += math.gcd(i, j)
    t = t + n * (n + 1) // 2
    return t // 2

G(100) - G_m(100)


# Obviously, that's an $O(n^2)$ computation, unavailable for $n = 10^11$. In fact, we want our result to be evaluated even less than $O(n)$, maybe $O\left(n^\frac{2}{3}\right)$? Well, first, we need to define something.

# In[4]:


# test
from __future__ import annotations

# https://codeforces.com/blog/entry/53925, we list all intervals $[a, b]$ in which $floor(n / i)$ is the same for all $a <= i <= b$.
def list_intervals(n: int) -> list[list[int]]:
    l = []
    i = 1
    la = 0
    while i <= n:
        la = n // (n // i)
        l.append([i, la])
        i = la + 1
    return l

list_intervals(100)



# Now we consider the sum $\sum_{l = 1}^n \left\lfloor \frac{n}{l} \right\rfloor^2 \phi(l)$. Let $[a_1, b_1], [a_2, b_2], \dots, [a_m, b_m]$ be the interval pairs returned by the `list_intervals` function. We know that in each interval, the value of $\left\lfloor \frac{n}{l} \right\rfloor$ is the same, and furthermore we can proof that the y are disjoint intervals that when union will be $[1, n]$. Thus $b_m = n$ and:
# 
# $$
# S(n) = \sum_{l = 1}^n \left\lfloor \frac{n}{l} \right\rfloor^2 \phi(l)  \\
# 
# = \sum_{i = 1}^m \sum_{j = a_i}^{b_i} \left\lfloor \frac{n}{j} \right\rfloor^2 \phi(j) 
# $$
# 
# But for each $j$ in the interval $[a_i, b_i]$, the value $\left\lfloor \frac{n}{j} \right\rfloor$ is constant. Let this value be $k_i$ (which we can obtain by $k_i = \left\lfloor \frac{n}{b_i} \right\rfloor$). Thus:
# 
# $$
# S(n) = \sum_{i = 1}^m \sum_{j = a_i}^{b_i} \left\lfloor \frac{n}{j} \right\rfloor^2 \phi(j) \\
# 
# = \sum_{i = 1}^m \sum_{j = a_i}^{b_i} {k_i}^2 \phi(j) \\
# 
# = \sum_{i = 1}^m k_i^2 \left( \sum_{j = a_i}^{b_i} \phi(j) \right)
# $$
# 
# Now what about the inner sum $\left( \sum_{j = a_i}^{b_i} \phi(j) \right)$? It seems that we need a way to evaluate it. Well, if we have a function $\Phi(n)$ that evaluates the partial sum $\Phi(n) = \sum_{i=1}^n \phi(n)$, then $\left( \sum_{j = a_i}^{b_i} \phi(j) \right) = \Phi(b_i) - \Phi(a_i - 1)$. 
# 
# In other words:
# 
# $$
# S(n) = \sum_{i = 1}^m k_i^2 (\Phi(b_i) - \Phi(a_i - 1)) \\
# 
# = \sum_{i = 1}^m \left\lfloor \frac{n}{b_i} \right\rfloor^2 (\Phi(b_i) - \Phi(a_i - 1))
# $$

# 
# 
# Which we can use this class!! Adapted source code from https://codeforces.com/blog/entry/54150. Given an integer $n$, the partial sums of multiplicative functions $f$ and $g$, and the partial sums of the Dirichlet Convolution $c = f * g$, it evaluates the sum $\sum_{i=1}^n f(i)$.
# 
# But we need to precompute the prefix sum of $k \geq \sqrt{n}$ values of $f$. In this case, we have $f(n) = \phi(n), g(n) = 1, c(n) = (f * g)(n) = n$. The partial sums therefore are $P_g(n) = \sum_{i=1}^n 1 = n$ and $P_c = \sum_{i=1}^n n = \frac{n(n + 1)}{2}$

# In[1]:


# precompute the prefix sum of the phi function. Luckily, sympy has a function!
# the input is n = 10^11, in which case k = 10^6 will suffice.

def phi_prefix_sum(n: int) -> list[int]:
    phi = [i for i in range(n + 1)]
    for i in range(2, n + 1):
        if phi[i] == i:
            for j in range(i, n + 1, i):
                phi[j] -= phi[j] // i

    l = [0]
    for i in range(1, n + 1):
        l.append(l[-1] + phi[i])
    return l

z = phi_prefix_sum(10 ** 6)

def get_phi_prefix_sum(n: int) -> int:
    return z[n]


# In[13]:


from collections.abc import Callable
from functools import cache
class PrefixMul:
    def __init__(self, p_f: Callable[[int], int], p_g: Callable[[int], int], p_c: Callable[[int], int], n: int = 0, th: int = 0) -> None:
        self.p_f = p_f
        self.p_g = p_g
        self.inv = p_g(1)
        self.p_c = p_c
        self.n = n
        self.th = th 
        self.mem: dict[int, int] = {}

    @cache
    def calc(self, x: int) -> int:
        if x <= self.th:
            return self.p_f(x)
        d = self.mem.get(x)
        if d is not None: 
            return d
        ans = 0
        i = 2
        while i <= x:
            la = x // (x // i)
            y = self.p_g(la)
            z = self.p_g(i - 1)
            ans = ans + (y - z) * self.calc(x // i)
            i = la + 1
        ans = self.p_c(x) - ans 
        ans //= self.inv
        self.mem[x] = ans
        return ans

    def solve(self, n: int, th: int | None = None) -> int:
        if n <= 0:
            return 0
        self.n = n
        if th is None:
            self.th = int(n ** (2 / 3))
        return self.calc(n)

p = PrefixMul(get_phi_prefix_sum, lambda x: x, lambda x: x * (x + 1) // 2)
p.solve(8)


# Test a larger interval...

# In[14]:


z = phi_prefix_sum(5 * 10 ** 6)

def get_phi_prefix_sum(n: int) -> int:
    return z[n]

p = PrefixMul(get_phi_prefix_sum, lambda x: x, lambda x: x * (x + 1) // 2)
p.solve(10 ** 7)


# NICE!!!! Now we just need to combine the final result:

# In[15]:


def S(n: int) -> int:
    # reuse the precomputed z for the phi function
    t = 0
    th = int(n ** (2/3)) + 100
    z = phi_prefix_sum(th)
    def get_phi_prefix_sum(n: int) -> int: 
        return z[n]
    p = PrefixMul(get_phi_prefix_sum, lambda x: x, lambda x: x * (x + 1) // 2)
    for interval in list_intervals(n):
        a, b = interval[:2]
        k = n // b
        x = p.solve(a - 1, th)
        y = p.solve(b, th)

        t += (k * k * (y - x))
    return t

def G_S(n: int) -> int:
    # evaluate G based on S
    return (S(n) + n * (n + 1) // 2) // 2 

G_S(10 ** 11)



# In[11]:


80710919967971216138364 % (998244353)


# WORKS!!!!

# In[ ]:


def G_S(n: int) -> int:
    # evaluate G based on S
    return (S(n) + n * (n + 1) // 2) // 2 



G_S(10 ** 11)


# Now anyway, we add a mod.

# In[47]:


from collections.abc import Callable
class PrefixMulMod:
    def __init__(self, p_f: Callable[[int], int], p_g: Callable[[int], int], p_c: Callable[[int], int], n: int = 0, th: int = 0, mod: int = 998244353) -> None:
        self.mod = mod
        self.p_f = lambda x: p_f(x) % self.mod
        self.p_g = lambda x: p_g(x) % self.mod
        self.inv = p_g(1) % self.mod
        self.p_c = lambda x: p_c(x) % self.mod
        self.n = n
        self.th = th 
        self.mem: dict[int, int] = {}

    def calc(self, x: int, debug: bool = False) -> int:
        if debug: 
            print(f"Evaluating x = {x}")
        if x <= self.th:
            return self.p_f(x) % self.mod
        d = self.mem.get(x) 
        if d is not None: 
            return d % self.mod
        ans = 0
        i = 2
        while i <= x:
            la = x // (x // i)
            y = self.p_g(la) % self.mod
            z = self.p_g(i - 1) % self.mod
            ans = ans + ((y - z) % self.mod) * self.calc(x // i) % self.mod
            i = la + 1
        ans = (self.p_c(x) - ans ) % self.mod
        # ans //= self.inv
        ans = ans * pow(self.inv, -1, self.mod) % self.mod
        self.mem[x] = ans % self.mod
        return ans % self.mod

    def solve(self, n: int, th: int | None = None, debug: bool = False) -> int:
        if n <= 0:
            return 0
        self.n = n
        if th is None:
            self.th = int(n ** (2 / 3))
        return self.calc(n, debug) % self.mod

def S_mod(n: int, mod: int) -> int:
    # reuse the precomputed z for the phi function
    t = 0
    p = PrefixMulMod(get_phi_prefix_sum, lambda x: x, lambda x: x * (x + 1) // 2, mod=mod)
    for interval in list_intervals(n):
        a, b = interval[:2]
        k = (n // b) % mod
        y = p.solve(b) % mod
        x = p.solve(a - 1) % mod
        t += (k * k % mod * (y - x) % mod)
    return t % mod


S_mod(2000, 998244353) == S(2000) % 998244353


# In[44]:


def G_S_mod(n: int, mod: int) -> int:
    # return (S(n) + n * (n + 1) // 2) // 2 
    s = S_mod(n, mod) % mod
    v = n % mod 
    p = v * (v + 1) % mod * pow(2, -1, mod) % mod
    return (s + p) % mod * pow(2, -1, mod) % mod

G_S_mod(10, 998244353)


# In[48]:


n = 10 ** 11
th = int(n ** (2/3)) + 10

z = phi_prefix_sum(th)

def get_phi_prefix_sum(n: int) -> int:
    return z[n]


G_S_mod(10 ** 11, 998244353)


# In[ ]:




