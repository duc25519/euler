#!/usr/bin/env python
# coding: utf-8

# We note that:
# 
# $$
# S_k(n) = \sum_{i=1}^n f_k(i) = \implies S_k(n) = S_k(n - 1) + f_k(n)
# $$
# 
# and we can live update $f_k(n)$ via it's recursive definition $f_k(n) = f_k(n - 1) + n^k$

# In[2]:


from sympy import isprime
A = 2 * 10 ** 9

primes = [i for i in range(A, A + 2000) if isprime(i)]
primes


# Well, time to relearn Lagrange...

# In[4]:


class Polynomial:
    def __init__(self, coefficients: list[int], mod: int) -> None:
        self.coefficients = coefficients
        self.mod = mod

    def evaluate(self, n: int) -> int:
        t = 1
        r = 0
        for i in self.coefficients:
            a = (i * t) % self.mod
            r = (r + a) % self.mod
            t = (t * n) % self.mod
        return r


p = Polynomial([0, 0, 1], primes[0])
p.evaluate(1)


# In[8]:


def lagrange_interpolate(data: list[tuple[int, int]], p: int, mod: int) -> int:
    # interpolates the polynomial define by data; 
    k = len(data)
    x = [i[0] for i in data]
    y = [i[1] for i in data]

    # basis polynomials
    l = [1 for _ in range(k)]
    r = 0

    for j in range(k):
        for m in range(k):
            if m != j:
                numerator = (p - x[m]) % mod
                denominator = (x[j] - x[m]) % mod
                l[j] = l[j] * numerator % mod * pow(denominator, -1, mod) % mod

        r = (r + (y[j] * l[j]) % mod) % mod
    return r

test_data = [(i, p.evaluate(i)) for i in range(1, 4)]
lagrange_interpolate(test_data, 5, p.mod)




# What happens if we intentionally overfit?

# In[9]:


p = Polynomial([0, 0, 1], primes[0])

test_data = [(i, p.evaluate(i)) for i in range(1, 10)]
lagrange_interpolate(test_data, 100, p.mod)


# A polynomial of degree $k$ has $k + 1$ coefficient. Consider the function $f_k(n) = \sum_{i = 1}^n i^k$. 
# 
# Naturally, this function is roughly analogous to the integral $\int_{i=1}^n i^k$, so it has degree $k + 1$ over $n$
# 
# Then we have the $S$ function, which is $S_k(n) = \sum_{i = 1}^n f_k(i)$, so that's degree $k + 2$. So we need $k + 3$ coefficients, which is k + 3 data points.

# In[ ]:


S_4_100 = 35375333830

def prefix_sum_mod(l: list[int], mod: int) -> list[int]:
    if len(l) == 0: return []
    result = [l[0] % mod]
    for i in range(1, len(l)):
        result.append((result[-1] + l[i]) % mod)
    return result

k = 4

for prime in primes:
    test_value = S_4_100 % prime
    powers = [pow(i, k, prime) for i in range(k + 5)]
    f = prefix_sum_mod(powers, prime)
    S = prefix_sum_mod(f, prime)
    a = lagrange_interpolate(list(enumerate(S)), 100, prime) % prime
    assert a == test_value



# Greenlight!

# In[14]:


t = 0
k = 10000

for prime in primes:
    powers = [pow(i, k, prime) for i in range(k + 5)]
    f = prefix_sum_mod(powers, prime)
    S = prefix_sum_mod(f, prime)
    a = lagrange_interpolate(list(enumerate(S)), 10 ** 12, prime) % prime
    print(prime, a)
    t += a
t


# In[ ]:




