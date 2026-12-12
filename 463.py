#!/usr/bin/env python
# coding: utf-8

# We note that:
# 
# $$
# f(4n + 3) \\
# = 3f(2n + 1) - 2f(n) \\ 
# = 2f(2n + 1) - f(n) + f(2n + 1) - f(n) \\
# = f(4n + 1) + f(2n + 1) - f(n) \\
# = f(4n + 1) + f(4n + 2) - f(4n)
# $$

# In[1]:


from functools import cache

@cache
def f(n: int) -> int:
    if n == 1 or n == 3: return n 
    if n % 2 == 0: return f(n // 2)
    k = n // 4
    return 2 * f(2*k + 1) - f(k) if n % 4 == 1 else 3 * f(2*k + 1) - 2 * f(k)

n = 100
S = 0
d = f(n)
t = 0
for i in range(1, n + 1):
    z = f(i)
    print(i, z)
    S += z
print(f"S = {S}")


# In[3]:


import numpy as np
from matplotlib import pyplot as plt
a = np.arange(1, 101)
b= [0]
for i in a:
    b.append(b[-1] + f(i))
b = b[1:]
plt.plot(a, b)


# In[ ]:




