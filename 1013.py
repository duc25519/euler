#!/usr/bin/env python
# coding: utf-8

# In[6]:


from sympy.ntheory import factorint

factorint(25)


# Let $n = \prod_{i = 1}^n {p_i}^{e_i}$ be the number with $25$ divisors. Let $d(n)$ be the number of divisors of $n$, and $\sigma(n)$ be the number. We have
# 
# $$
# \sigma(n) = \prod_{i = 1}^n (e_i + 1) = 25
# $$
# 
# Since $25 = 5^2$, this means we either have one value $e_1 = 24$ or two values $e_1 = 4, e_2 = 4$.
# 
# If $e_1 = 24$ then $n = k^{24}$ and $\sigma(n) = \frac{k^{25} - 1}{k - 1}$ for prime $k$. Since $n \leq 10 ** 15$, we have $k \leq \sqrt[24]{10 ^ {15}} \approx 4.21$. Since $k$ is a prime, we have either $k = 2$ or $k = 3$. We can verify them directly:

# In[7]:


for k in [2, 3]:
    sigma = (k ** 25 - 1) // (k - 1)
    if sigma % 25 == 0:
        print(sigma)


# So no values. We check the second case: $e_1 = 4$ and $e_2 = 4$. Since $n <= 10^{15}$, that means $p_1$ and $p_2$ are bounded above by $\sqrt[4]{10^{15}} \approx 5623.41$.
# 
# Furthermore, since $n = {p_1}^4 {p_2}^4 \leq 10^{15}$, we have $p_1 p_2 \leq \sqrt[4]{10^{15}} = 5623.41$

# In[9]:


from sympy import sieve

t = 0
sieve._reset()
sieve.extend(6000)

l = sieve._list

for i in range(len(l)):
    for j in range(i + 1, len(l)):
        p1 = l[i]
        p2 = l[j]

        n = (p1 * p2) ** 4
        if n > 10 ** 15: break

        sigma = (p1 ** 5 - 1) * (p2 ** 5 - 1) // ((p1 - 1) * (p2 - 1))
        if sigma % 25 == 0:
            print(p1, p2)
            print(f"n = {n}, sigma = {sigma}")
            t += n
t


# In[ ]:




