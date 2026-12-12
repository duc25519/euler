#!/usr/bin/env python
# coding: utf-8

# We note that since $a_{2n} = 2a_n$ and $a_{2n + 1} = a_n - 3a_{n + 1}$, we have:
# 
# $$
# S(2n) = \sum_{i = 1}^{2n} a_n = \sum_{i = 1}^n a_{2i} + \sum_{i = 1}^n a_{2i - 1} \\
# = 2 \sum_{i = 1}^n a_{n} + a_1 +  \sum_{i = 1}^{n - 1} a_{2i + 1} \\
# = 2S(n) + a_1 + \sum_{i = 1}^{n - 1} (a_i - 3a_{i + 1}) \\
# = 2S(n) + a_1 + \sum_{i = 1}^{n - 1} a_i - 3\sum_{i = 1}^{n - 1} a_{i + 1} \\
# = 2S(n) + a_1 + S(n - 1) - 3(S(n) - a_1) \\
# = S(n - 1) - S(n) + 4a_1
# $$

# In[15]:


from functools import cache

@cache
def a(n: int) -> int:
    if n == 1: return 1
    if n % 2 == 0:
        return 2 * a(n // 2)
    return a(n // 2) - 3 * a(n // 2 + 1)

@cache
def S(n: int, debug: bool = True) -> int:
    if debug: print(f"Evaluating S({n}) = {S(n, False)}")
    if n == 1: return 1
    if n == 2: return 3
    if n % 2 == 0:
        k = n // 2
        return -a(k) + 4 * a(1)
    return S(n - 1) + a(n)

t = 0
for i in range(1, 11):
    t += a(i)
print(t, S(10))



# In[16]:


S(10 ** 12)


# 
