#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# To solve this, we look at 2 numbers $a$ and $b$, and define $S(a, b)$ as the smallest number ending with $a$ divisble by $b$. Define $n$ as the number of digits for $a$. Then:
# 
# $$
# \begin{matrix}
# S(a, b) = k * 10^n + a, & S(a, b) \mod b = 0 \\~\\
# \Rightarrow k * 10^n \equiv b - a \pmod{b} \\~\\
# \Rightarrow k \equiv (b - a) * 10^{-n} \pmod{b}
# \end{matrix}
# $$
# 
# Then we obtain $k$ and calculate the original number.

# In[2]:


def S(a: int, b: int) -> int:
    n = len(str(a))
    try:
        k = ((b - a) * pow(10, -n, b)) % b
    except ValueError:
        return 0
    return k * 10 ** n + a

S(19, 23)


# In[3]:


# sieve of erat

m = 2 * 10 ** 6 
l = [True for i in range(m + 1)]
l[0] = False
l[1] = False

i = 2
while i * i < m:
    if l[i]:
        for p in range(i * i, m + 1, i):
            l[p] = False
    i += 1

z = []
for i in range(2, m + 1):
    if l[i]:
        z.append(i)

print(z[:20])



# In[4]:


z = z[2:]


# In[5]:


t = 0
for i in range(len(z) - 1):
    if z[i] != 3 and z[i] < 10 ** 6:
        t += S(z[i], z[i + 1])
t


# In[6]:


S(3, 5)


# In[ ]:




