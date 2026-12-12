#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math


# We have
# 
# $$
# \varphi(n) = n \prod_{p \ | \ n} \left(1 - \frac{1}{p} \right)
# $$
# 
# and we define 
# 
# $$
# p(n) = \frac{\varphi(n)}{n} = \prod_{p \ | \ n} \left(1 - \frac{1}{p} \right) \\~\\
# \Rightarrow 
# \begin{cases}
# \varphi(n) = np(n) \\
# p(n ^ i) = p(n) \Rightarrow \varphi(n^i) = n^ip(n)
# \end{cases}
# $$
# 
# So now let's evaluate $f(n)$ without the mod.:
# 
# $$
# f(n) = \sum_{i = 1}^n \varphi(n^i)\\~\\
# = \sum_{i = 1}^n n^i p(n) \\~\\
# = p(n) \sum_{i = 1}^n \left( n^i \right) \\~\\
# = np(n) \left( \frac{n^n - 1}{n - 1} \right)
# = \varphi(n) \left( \frac{n^n - 1}{n - 1} \right)
# $$
# 
# Now, this is where the $\mod{(n + 1)}$ comes into play. We have $n \equiv -1 \pmod{(n + 1)}$ and:
# 
# $$
# f(n) \equiv \varphi(n) \left( \frac{(-1)^{(n)} - 1}{-2} \right) \mod{(n + 1)}
# $$

# 
