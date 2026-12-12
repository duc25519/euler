#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import Tuple
import math

def is_square(n: int) -> bool:
    a = math.isqrt(n)
    return a * a == n

def min_k(n: int) -> int:
    # find min k so that 4kn + 1 is square
    k = 0
    while True:
        k += 1
        if is_square(4 * k * n + 1):
            return k

def a(n: int) -> int:
    for i in range(n - 1, -1, -1):
        if i * (i - 1) % n == 0:
            return i

for i in range(1, 35):
    print(i, a(i))



# Anyways, I suspect some formulas.

# In[2]:


from typing import List

def euler_phi_to_n(n: int) -> List[int]:
    p = [i for i in range(n + 1)]
    for i in range(2, n + 1):
        if p[i] == i:
            for j in range(i, n + 1, i):
                p[j] -= p[j] // i
    return p

euler_phi_to_n(6)


# In[3]:


import numpy as np

n = 15
print([int(i) for i in (np.arange(1, n + 1) - np.array(euler_phi_to_n(n)[1:]))])
print([a(i) for i in range(1, n + 1)])


# In[4]:


n = 30
l = [int(i) for i in (np.arange(1, n + 1) - np.array(euler_phi_to_n(n)[1:]))]
p = [a(i) for i in range(1, n + 1)]
z = []
for i, t in enumerate(zip(l, p)):
    x = t[0]
    y = t[1]
    if x != y:
        z.append(i)
print(z)


# Ok, so I realized why the value $M(n)$ with $n$ prime must be $1$. Since $a < n$, $a$ has a modular inverse $a^{-1} \pmod n$ and therefore:
# 
# $$
# a^2 \equiv a \pmod n \\
# \implies a \equiv a^2 \times a^{-1 }\equiv a \times  a^{-1} \equiv 1 \pmod n
# $$
# 
# and therefore $a = 1$

# Another pattern I see appears to be that for prime powers, the value is $1$ too... Can I prove it?
# 
# Let $p^k$ be some prime power. If $a^2 \equiv a \pmod {p^k}$, then $p^k \mid a^2 - a = a(a - 1)$. 
# 
# Since $a - 1 < a < p^k$, we assume that there are non-negative values $m, n$ such that $m + n \geq k$ and $p^m \mid a$ and $p^n \mid a - 1$.
# 
# If $m, n \geq 1$, we have $p \mid \ p^m \mid a$ and $p \mid p^n \mid a - 1$, and therefore $p \mid a - (a - 1) = 1$, which is invalid since $p$ is a prime. Therefore at least one of $m, n$ must be equal to zero.
# 
# If $m = 0$, then $p^k | a - 1$. However, since $a - 1 < a < p^k$, this only happens if $a - 1 = 0 \implies a = 1$
# 
# If $n = 0$, then $p^k | a$. However, since $a < p^k$, this only happens if $a = 0$
# 
# Thus, for prime power $p^k$, the value is always $1$. 
# 
# Now we need to analyze values that are not prime powers...

# The value at $n = 1$ will be $a = 0$

# 

# In[5]:


def is_not_prime_power(n: int) -> bool:
    s = set()
    while n % 2 == 0: 
        s.add(2)
        n //= 2
    while n % 3 == 0: 
        s.add(3)
        n //= 3
        if len(s) > 1:
            return True

    i = 5
    while n > 1:
        while n % i == 0:
            s.add(i)
            n //= i
            if len(s) > 1:
                return True
        while n % (i + 2) == 0:
            s.add(i + 2)
            n //= (i + 2)
            if len(s) > 1:
                return True
        i += 6
    return False

def is_prime_power(n: int) -> bool:
    # convenience
    return not is_not_prime_power(n)


# In[6]:


is_not_prime_power(1)


# In[7]:


for i in range(1, 100 + 1):
    if is_not_prime_power(i):
        print(i, a(i))


# There are 2 types of non-prime-powers. 
# 
# For the first, you can see that the value $a(i) = i - \text{largest prime power factor of } i$
# 
# For the second, you can see that the value $a(i) = i - \text{largest prime power factor of }i + 1$
# 
# But I don't think the problem is so simple
# 

# In[8]:


def largest_prime_power_factor(n: int) -> int:
    d: dict[int, int] = {}
    while n % 2 == 0:
        if d.get(2) is None: d[2] = 1
        else: d[2] += 1
        n //= 2
    while n % 3 == 0:
        if d.get(3) is None: d[3] = 1
        else: d[3] += 1
        n //= 3

    i = 5
    while n > 1:
        while n % i == 0:
            if d.get(i) is None: d[i] = 1
            else: d[i] += 1
            n //= i
        while n % (i + 2) == 0:
            if d.get(i + 2) is None: d[i + 2] = 1
            else: d[i + 2] += 1
            n //= (i + 2)
        i += 6
    t = 1
    for i in d:
        t = max(t, i ** d[i])
    return t


# wait this problem might have to do with factoring
# 
# 

# In[9]:


def factor(n: int) -> dict[int, int]:
    d: dict[int, int] = {}
    while n % 2 == 0:
        if d.get(2) is None: d[2] = 1
        else: d[2] += 1
        n //= 2
    while n % 3 == 0:
        if d.get(3) is None: d[3] = 1
        else: d[3] += 1
        n //= 3

    i = 5
    while n > 1:
        while n % i == 0:
            if d.get(i) is None: d[i] = 1
            else: d[i] += 1
            n //= i
        while n % (i + 2) == 0:
            if d.get(i + 2) is None: d[i + 2] = 1
            else: d[i + 2] += 1
            n //= (i + 2)
        i += 6
    return d

def largest_prime_power_factor(n: int) -> int:
    d = factor(n)
    t = 1
    for i in d:
        t = max(t, i ** d[i])
    return t

def number_of_factors(n: int) -> int:
    return len(factor(n))


# In[10]:


from typing import  Dict, List

def classify(i: int) -> int:
    z = largest_prime_power_factor(i)
    v = a(i)
    if i <= 1: 
        # 1 is the only value
        return 0
    elif v == i - z:
        return 1
    elif v == i - z + 1:
        return 2
    else:
        return 3

c: Dict[int, List[int]]  = {0: [], 1: [], 2: [], 3: []}
for i in range(1, 100):
    if is_not_prime_power(i): 
        c[classify(i)].append(i)
for i in [1, 2, 3]:
    print(f"Type {i}:", c[i])
    print("Length:", len(c[i]))


# In[11]:


for i in [1, 2, 3]:
    print(f"Type {i}")
    print("Number of factor list:", [number_of_factors(j) for j in c[i]])


# New idea: iterate over divisors and do a CRT problem.
# 
# For example, $M(6) = 4$, and that's because $6 \mid 4(4 - 1) = 12$. If we decompose $6 = 2 \times 3$, then we have $2 \mid 4$ and $3 \mid 3$. So for numbers that ar enot prime powers, we have a new idea.
# 
# Since they are not prime powers, every non-prime power $n$ can be written as $n = st$, with $s, t$ coprime. 
# 
# Then we need to solve the Chinese Remainder Theorem problem:
# 
# $$
# \begin{cases}
# a \equiv 0 \pmod s \\ 
# a \equiv 1 \pmod t \\ 
# \end{cases}
# $$
# 
# or 
# 
# $$
# \begin{cases}
# a \equiv 1 \pmod s \\ 
# a \equiv 0 \pmod t \\ 
# \end{cases}
# $$
# 
# thus we have our new idea

# In[12]:


def extended_euclid(a: int, b: int) -> Tuple[int, int, int]:
    s = 0
    o_s = 1
    r = b
    o_r = a

    while r != 0:
        q = o_r // r
        o_r, r = r, o_r - q * r
        o_s, s = s, o_s - q * s

    b_t = 1
    if b != 0:
        b_t = (o_r - o_s * a) // b
    else:
        b_t = 0

    return (o_s, b_t, o_r)

extended_euclid(28, 16)


# In[25]:


def crt_2(A: Tuple[int, int], M: Tuple[int, int]) -> Tuple[int, int]:
    a1, a2 = A
    m1, m2 = M
    assert math.gcd(m1, m2) == 1, f"GCD not equal to 1: {m1}, {m2}"
    n1 = pow(m1, -1, m2)
    n2 = pow(m2, -1, m1)
    t = a1 * m2 * n2 + a2 * m1 * n1
    return (t % (m1 * m2), m1 * m2)

def a_c1(s: int, t: int) -> int:
    return crt_2((0, 1), (s, t))[0]

def a_c2(s: int, t: int) -> int:
    return crt_2((1, 0), (s, t))[0]

def z(n: int) -> int:
    if is_prime_power(n): return 1
    else:
        z = math.isqrt(n)
        while not (n % z == 0 and math.gcd(z, n // z) == 1): z -= 1
        return z

z(18)


# In[26]:


def max_a(n: int) -> int:
    c = z(n)
    d = n // c
    return max(a_c1(c, d), a_c2(c, d))

max_a(35)


# we need a better search strategy...

# In[ ]:


def max_a(n: int) -> int:
    if n == 1: return 0
    d = factor(n)
    if len(d) <= 1: return 1
    # print(list(d))
    v = list(d)[0]
    c = v ** d[v]
    d = n // c
    return max(a_c1(c, d), a_c2(c, d))

t = 0
for i in range(1, 10 ** 7 + 1):
    t += max_a(i)
    if i % 1000 == 0:
        print(f"Status: i = {i}, t = {t}")


# In[ ]:





# 
