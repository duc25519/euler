#!/usr/bin/env python
# coding: utf-8

# Using alternate notation from https://arxiv.org/pdf/0710.3217 ...

# In[16]:


from functools import cache
from math import gcd

A: dict[int, int] = {1: -1, 2: -1, 3: -1, 4: 13, }
G: dict[int, int] = {}

@cache
def a(n: int) -> int:
    if A.get(n) is not None: 
        return A[n]
    else: 
        z = a(n - 1) + gcd(n, a(n - 1))
        A[n] = z
        return z

def g(n: int) -> int:
    if G.get(n) is not None: 
        return G[n]
    else:
        z = a(n) - a(n - 1)
        G[n] = z 
        return z

g(10)


# See section 3 of the paper

# In[17]:


from sympy.ntheory import factorint

min(factorint(1001))


# In[18]:


def find_n2(n1: int) -> int:
    assert a(n1) % n1 == 0 and a(n1) // n1 in [2, 3], "Assertion Error: Must have a(n1) == 2 * n1 or a(n1) == 3 * n1"
    # g = a(n) - 
    r = a(n1) // n1 
    d = (r - 1) * n1 - 1
    p = min(factorint(d))
    n2 = n1 + (p - 1) // (r - 1)
    G[n2] = p 
    A[n2] = r * n2
    return n2

find_n2(17)



# In[19]:


N = 10 ** 6
n1 = 9
for i in range(1000):
    n2 = find_n2(n1)
    if n2 > N:
        break

    print(i, n2, a(n2))
    n1 = n2
for i in range(n1 + 1, N + 1):
    A[i] = A[i - 1] + gcd(i, A[i - 1])
print(A[N])


# In[ ]:


A# a(1000)


# In[35]:


def mod(j: int, a: int, b: int)-> int:
    # the unique number x \equiv a \pmod b such that j <= x < j + b
    a %= b 
    z = j % b 
    return j + (a - z) % b 

def delta(n: int, debug: bool = False) -> int:
    # delta (n) = a(n - 1) - n = a(n) - g(n) - n
    if debug: 
        print(f"a(n) = {a(n)}")
        print(f"g(n) = {g(n)}")
        # print(f"a(n) = {a(n)}")
    delta = a(n) - g(n) - n
    if A.get(n - 1) is None:
        A[n - 1] = n + delta
    return delta

delta(15, True)



# In[48]:


def K(n: int, gcd_assert: bool = False) -> int:
    # min k so that 
    d = delta(n)
    # print(d)
    t = 10 ** 100
    for p in factorint(d):
        t = min(t, mod(1, -n, p))
    if A.get(n) is None:
        A[n] = n + d + t
    if gcd_assert:
        print(f"n = {n}")
        print(f"a({n - 1}) = {a(n - 1)}")
        print(f"k = {t}")
        print(f"GCD test: GCD({n} + k, a({n - 1}) + k) = {gcd(n + t, a(n - 1) +  t)}")
    return t

K(18, True)


# In[49]:


K(20, True)


# In[ ]:


# experiement 

A = {}
G = {}


# In[54]:


def find_n2(n1: int) -> int:
    assert a(n1) % n1 == 0 and a(n1) // n1 in [2, 3], "Assertion Error: Must have a(n1) == 2 * n1 or a(n1) == 3 * n1"
    # g = a(n) - 
    r = a(n1) // n1 
    d = (r - 1) * n1 - 1
    p = min(factorint(d))
    n2 = n1 + (p - 1) // (r - 1)
    G[n2] = p 
    A[n2] = r * n2
    return n2

N = 10 ** 15
n1 = 9
for i in range(1000):
    n2 = find_n2(n1)
    if n2 > N:
        break

    print(i, n2, a(n2))
    n1 = n2
# for i in range(n1 + 1, N + 1):
#     A[i] = A[i - 1] + gcd(i, A[i - 1])
# print(A[N])


# In[55]:


n1
while n1 < N:
    k = K(n1)
    n1 += k
    print(n1)


# In[53]:


factorint(812107)


# In[ ]:




