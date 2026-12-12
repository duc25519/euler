#!/usr/bin/env python
# coding: utf-8

# Method: Lifting
# 
# We have a quadratic $n^2 - 3n - 1 \equiv 0 \pmod p^2$, and we use a *lift*. First, consider the quadratic equation, we have: $\Delta = 3^2 - 4 * (-1) = 13$, and the roots are respectively 
# 
# $$
# \frac{3 \pm \sqrt{13}}{2} \pmod {p^2}
# $$
# 
# For the denominator of $2$, a brute force check reveals no solutions for $p = 2$ and $p = 3$. But for larger primes, this is where we need to perform lifting, to evaluate $\sqrt{13} \pmod {p^2}$
# 
# First, we use Tonelli-Shanks to find $x = \sqrt{13} \mod p$. Then, we perform a *lift* by setting $r = x + tp$ to find the root:
# 
# 
# $$
# r = x + tp \\
# (x + tp)^2 \equiv a \pmod {p^2} \\
# x^2 + 2xtp + t^2p^2 \equiv a \pmod {p^2} \\
# x^2 + 2xtp \equiv a \pmod {p^2} \\
# $$
# 
# We note that $x^2 \equiv a \pmod p$, and let $c = \frac{a - x^2}{p}$. Therefore $c \equiv 2xt \pmod p \implies t \equiv c(2x)^{-1} \pmod p$.
# 
# Once you obtain $t$, substitute it back to $r = x + tp \mod p^2$ to find $r$

# In[5]:


def legendre(a: int, p: int) -> int:
    return pow(a, (p - 1) // 2, p)

def tonelli_shanks(a: int, p: int) -> int:
    if p == 2: return a % 2

    a %= p
    if legendre(a, p) != 1: 
        return -1

    s = 0
    q = p - 1
    while q % 2 == 0:
        s += 1
        q //= 2
    z = 2
    while legendre(z, p) != p - 1: z += 1
    x = pow(a, (q + 1) // 2, p)
    b = pow(a, q, p)
    while b % p != 1:
        m = 0
        v = 1
        while pow(b, v, p) != 1:
            m += 1
            v *= 2
        e = q * pow(2, s - m - 1)
        # print(z, e, p)
        u = pow(z, e, p)
        x = (x * u) % p 
        b = (b * u * u) % p
    return x

tonelli_shanks(4, 13)


# Does Tonelli-Shanks work over prime powers? Let's find out...

# In[ ]:


def tonelli_shanks_square(a: int, p: int) -> int:
    # finds x so that x^2 = a mod p^2
    x = tonelli_shanks(a, p)
    if x == -1: return -1

    c = (a - x * x) // p
    t = c * pow(2 * x, -1, p) % p
    return (x + t * p) % (p * p)

tonelli_shanks_square(4, 13)



# In[16]:


def R(p: int) -> int:
    # n^2 - 3n - 1 = 0 mod p^2

    # handles things differently?

    if p == 2:
        return 0

    delta = 3 * 3 - 4 * 1 * (-1) 


    # -b \pm sqrt(delta) / 2a
    b = 3
    s = tonelli_shanks_square(delta, p)
    if s == -1: return 0
    x1 = (b + s) * pow(2, -1, p * p) % (p * p)
    x2 = (b - s) * pow(2, -1, p * p) % (p * p)
    return min(x1, x2)

def R_manual(p: int) -> int:
    for i in range(2, p * p):
        if (i * i - 3 * i - 1) % (p * p) == 0:
            return i
    return 0



# In[19]:


R(31)


# In[20]:


from sympy.ntheory import isprime
t = 0
z = 0
for i in range(10 ** 7):
    if isprime(i):
        z = R(i)
        print(i, z)
        t += z 


# In[21]:


t


# In[ ]:




