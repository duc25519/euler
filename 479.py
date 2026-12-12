#!/usr/bin/env python
# coding: utf-8

# We have:
# 
# $$
# \frac{1}{x} = \left(\frac{k}{x}\right)^2 (k + x^2) - kx \\~\\
# \iff x = k^2 (k + x^2) - kx^3 \\~\\
# \iff x = k^3 + k^2 x^2 - kx^3 \\~\\
# \iff kx^3 - k^2 x^2 + x - k^3 = 0 \\~\\
# $$
# 
# Let $a_k, b_k, c_k$ be the roots of the equation. Applying Viete's formulas:
# 
# $$
# \begin{cases}
# a_k + b_k + c_k = -\frac{-k^2}{k} = k \\~\\
# a_k b_k + b_k c_k + a_k c_k = \frac{1}{k} \\~\\ 
# a_k b_k c_k = -\frac{-k^3}{k} = k^2 
# \end{cases}
# $$
# 
# Therefore:
# 
# $$
# (a_k + b_k)^p (b_k + c_k)^p (c_k + a_k)^p \\~\\ 
# = \left((a_k + b_k)(b_k + c_k)(c_k + a_k)\right)^p \\~\\
# = \left( ((a_k + b_k + c_k) - c_k) ((a_k + b_k + c_k) - b_k) ((a_k + b_k + c_k) - a_k)  \right)^p \\~\\
# = \left( (k - a_k)(k - b_k)(k - c_k) \right)^p \\~\\
# = \left( k^3 - (a_k + b_k + c_k) k^2 + (a_k b_k + b_k c_k + a_k c_k) k - a_k b_k c_k \right)^p \\~\\
# = \left( k^3 - k k^2 + \frac{1}{k} k -k^2 \right)^p \\~\\
# = \left(1 - k^2 \right)^p
# $$

# Therefore:
# 
# $$
# S(n)
# $$

# checking my derivations...

# In[32]:


from sympy import Eq, nsolve, I, nroots, together, all_roots, simplify
from sympy.abc import x

k = 5
p = 2


lhs = 1 / x
rhs =(k / x) ** 2 * (k + x ** 2) - k * x

poly = together(lhs - rhs).as_numer_denom()[0]

a, b, c = nroots(poly, n=30)[:3]

for expression in [
    a + b + c, 
    a * b + b * c + a * c, 
    a * b * c, 
    (a + b) * (b + c) * (c + a)
]:
    print(simplify(expression))


# which is close, respectively, to $k = 5, \frac{1}{k} = 0.2, k^2 = 25$, and $1 - k^2 = 24$.

# We have:
# 
# $$
# S(n) = \sum_{p = 1}^n \sum_{k = 1}^n (a_k + b_k)^p (b_k + c_k)^p (c_k + a_k)^p \\~\\
# = \sum_{p = 1}^n \sum_{k = 1}^n (1-k^2)^p
# $$
# 
# We can interchange the sums:
# 
# $$
# S(n) = \sum_{k = 1}^n \sum_{p = 1}^n (1 - k^2)^p
# $$
# 
# Let $r = 1 - k^2$ and note that $\sum_{p = 1}^n (1 - k^2)^p = \sum_{p = 1}^n r^p = \left(\sum_{p = 0}^n r^p\right) - 1 = \frac{1 - r^{n + 1}}{1 - r} - 1$. Now just sum that up over $k$ and take mods!

# In[37]:


# wait
# so you're telling me Python's pow function support negative inputs
n = 10 ** 6
mod = 10 ** 9 + 7
t = 0

for k in range(1, n + 1):
    r = (1 - k * k) % mod
    v = pow(r, n + 1, mod)
    s = (1 - v) % mod * pow(1 - r, -1, mod) - 1
    t = (t + (s % mod)) % mod

t 


# bonus: how big is $S(n)$ really?
# 

# In[ ]:


#

