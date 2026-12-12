#!/usr/bin/env python
# coding: utf-8

# Let $i = \frac{b}{2}$, then $h = 2i \pm 1$
# 
# Then either 
# 
# $$
# L^2 = h^2 + i^2 = (2i + 1)^2 + i ^ 2 =  5i^2 + 4i + 1
# $$
# 
# or 
# 
# $$
# L^2 = h^2 + i^2 = (2i - 1)^2 + i ^ 2 =  5i^2 - 4i + 1
# $$
# 
# We note that either value of $L^2$ must be a square. Since $(2i)^2 = 4i^2 < 5i^2 - 4i + 1 < (3i)^2 = 9i^2$, let $5i^2 \pm 4i + 1 = (2i + k)^2 = 4i^2 + 4ik + k^2$.
# 
# therefore, we have two cases:
# 
# $$
# 5i^2 + 4i + 1 = 4i^2 + 4ik + k^2 \\ 
# \implies i^2 + 4(1 - k) i + (1-k^2) = 0 \\
# \implies i^2 + 4 (1 - k) i + (1 - k) (1 + k) = 0
# $$
# 
# We can solve this quadratic with $k$ as the hyperparameter. 
# 
# $$
# \Delta^\prime = 4(1 - k)^2 - (1 - k)(1 + k) = (1 - k)(4 - 4k) - (1 - k)(1 + k) \\
# 
# = (1 - k)(-3 - 5k) = (k - 1)(5k + 3)
# $$
# 

# In[7]:


from math import isqrt

def is_square(n: int) -> int:
    a = isqrt(n)
    return a if a * a == n else -1

l = []
h = 3
while len(l) < 4:
    for b in [h - 1, h + 1]:
        i = b // 2
        z = h ** 2 + i ** 2
        a = is_square(z)
        if a > -1:
            k = a - 2 * i
            l.append((i, k, a))
    h += 2
l


# 
