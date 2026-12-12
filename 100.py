#!/usr/bin/env python
# coding: utf-8

# Consider having $B$ blue discs and $T$ discs in total (number of red discs $R = T - B$). The probability of getting 2 blue discs is:
# 
# $$
# \frac{B}{T} \times \frac{B - 1}{T - 1} = \frac{B(B-1)}{T(T-1)}
# $$
# 
# thus we need to find values so that this product equal $\frac{1}{2}$
# 
# We have
# 
# $$
# 2B(B-1) = T(T-1) \\ \implies 2B^2 - 2B = T^2 - T
# $$

# In[1]:


import math

def is_square(n: int) -> bool:
    if n < 0: return False
    a = math.isqrt(n)
    return a * a == n

def search_B(T: int) -> int | None:
    a = T * (T - 1) // 2
    # solve B^2 - B - a  = 0
    d = 1 + 4 * a

    if not is_square(d): return None
    return (1 + math.isqrt(d)) // 2  

for T in range(1000):
    B = search_B(T)
    if B is not None:
        print(T, B, T - B)


# In[2]:


T = 10 ** 12
while True:
    b =  search_B(T)
    if b is not None:
        print(T, b)
        break


# In[ ]:




