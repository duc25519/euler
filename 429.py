#!/usr/bin/env python
# coding: utf-8

# For a natural number $n$, let $p_1, p_2, \dots, p_m$ be the primes less than or equal to $n$. We have:
# 
# $$
# n! = \prod_{i = 1}^m {p_i}^{a_i}
# $$
# 
# for some natural numbers $a_1, a_2, \dots, a_m$ (and their exact values can be determined using Legendre's formula). Therefore, any divisor of $n!$ must also have the form $\prod_{i = 1}^m {p_i}^{b_i}$ with $b_i <= a_i \forall i$.
# 
# Let $d = \prod_{i = 1}^m {p_i}^{b_i}$ be such a divisor. Then $\frac{n}{d} = \prod_{i = 1}^m {p_i}^{a_i - b_i}$ and:
# 
# $$
# \gcd\left(d, \frac{n}{d} \right) = \prod_{i = 1}^m {p_i}^{\min(b_i, a_i - b_i)}
# $$
# 
# If $d$ is an unitary divisor, then $\gcd\left(d, \frac{n}{d} \right) = \prod_{i = 1}^m {p_i}^{\min(b_i, a_i - b_i)} = 1$, and therefore 
# 
# $$
# \forall i: {p_i}^{\min(b_i, a_i - b_i)} \implies \forall i: min(b_i, a_i - b_i) = 0
# $$
# 
# Since $a_i$ are fixed positive integers, we have $min(b_i, a_i - b_i) = 0$ means either $b_i = 0$ or $b_i = a_i$. We can, in fact, write $b_i = ca_i$ with $c \in \{0, 1\}: b_i = 0 \iff ca_i = 0 \iff c = 0$, and $b_i = a_i \iff ca_i = a_i \iff c = 1$, as $a_i > 0$.
# 
# Thus an unitary divisor $d$ would be $\prod_{i = 1}^m {p_i}^{c_i a_i}$ with $c_i \in \{0, 1\}$, and thus we have $2^m$ such values.

# In[ ]:





# In this problem, the reason I proposed the formula of $n!$ above is because we are asked to evaluate $S(4!)$ and $S(10^8!)$ respectively. 
# 
# For now, let's define $S'(n!)$ as the formula for sum of all unitary divisors. Don't worry about the original $S(n)$
# 
# We obtain the formula for $S'(n!)$:
# 
# $$
# S'(n!) = \sum_{(c_1, c_2, \dots, c_m) \in \{0, 1\}^m} \prod_{i = 1}^m {p_i}^{c_i a_i}
# $$
# 
# and in fact we can calculate $S(n)$ by changing the $c_i$ to be in $\{0, 2\}$ instead of $\{0, 1\}$.

# First, consider what happens if $c_1$ changes. if $A$ is the sum of all the products (that is, $A = \sum_{(c_2, c_3, \dots, c_m) \in \{0, 1\}^{m - 1}} \prod_{i = 1}^m {p_i}^{c_i a_i}$), then the sum $S'(n!) = A(1 + {p_1}^{a_1})$. 
# 
# In fact, we have the following:
# 
# $$
# S'(n!) = \prod_{i = 1}^m (1 + {p_i}^{a_i})
# $$
# 
# We can proof with induction:
# 
# If there are one value $p_1$, then the sum is indeed $A = (1 + {p_1}^{a_1}) as those are the only two unitary divisors. Similar to $n = 2$ (the case $4!$ statisfies this, as it has two primes $p_1 = 2, p_2 = 3$!):
# 
# $$
# 1 + {p_1}^{a_1} +{p_2} ^ {a_2} +  {p_1}^{a_1} {p_2} ^ {a_2} = 1 + x + y + xy = (x + 1)(y + 1)
# $$
# 
# in which we make the subtitution $x = {p_1} ^ {a_1}, y = {p_2} ^ {a_2}$. 
# 
# The formula is true with $m = 1, 2$. Assume that it's true with $m = k$. For $m = k + 1$, and let $A = S'(n!)$ with $k$ primes:
# 
# $$
# S'(n!) = \sum_{(c_1, c_2, \dots, c_{k + 1}) \in \{0, 1\}^{k + 1}} \prod_{i = 1}^{k + 1} {p_i}^{c_i a_i} \\
# = \sum_{
#     (c_1, c_2, \dots, c_k, 0) \\ c_2, \dots, (c_1, c_2, \dots, c_k) \in \{0, 1\}^{k}
#     } \prod_{i = 1}^{k + 1} {p_i}^{c_i a_i} + \sum_{
#     (c_1, c_2, \dots, c_k, 1) \\ c_2, \dots, (c_1, c_2, \dots, c_k) \in \{0, 1\}^{k}
#     } \prod_{i = 1}^{k + 1} {p_i}^{c_i a_i}\\
#     
# $$
# 
# The sum is split into two values. In the first, we note that since ${p_i}^{0} = 1$, every term in the product reduces to the $S'(n!)$ sum-product of the first $m$ primes, equal to $A$. The latter one contains ${p_{k + 1}}^{a_{k + 1}}$ in every product, thus we can split it out: 
# 
# $$
# \sum_{
#     (c_1, c_2, \dots, c_k, 1) \\ c_2, \dots, (c_1, c_2, \dots, c_k) \in \{0, 1\}^{k}
#     } \prod_{i = 1}^{k + 1} {p_i}^{c_i a_i} = {p_{k + 1}}^{a_{k + 1} \sum_{(c_1, c_2, \dots, c_{k}) \in \{0, 1\}^{k}} \prod_{i = 1}^{k} {p_i}^{c_i a_i}} \\ 
#     = {p_{k + 1}}^{a_{k + 1}} A
# $$
# 
# thus their sum is $({p_{k + 1}}^{a_{k + 1}} + 1)A$, proving the statement.
# 

# $$

# In[8]:


from sympy import sieve
MOD = 10 ** 9 + 9

def legendre(p: int, n: int) -> int:
    t = 0
    while n > 0:
        t += n // p
        n //= p 
    return t

legendre(3, 5)


# In[9]:


legendre(2, 10 ** 8)


# In[10]:


from sympy.ntheory import isprime

def S(n: int) -> int:
    d = {}
    for i in range(2, n + 1):
        if isprime(i):
            d[i] = legendre(i, n)
    t = 1
    for p, a in d.items():
        v = pow(p, 2 * a, MOD)
        t = t * (1 + v) % MOD
    return t

S(4)


# In[11]:


S(10 ** 8)


# In[ ]:




