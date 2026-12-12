#!/usr/bin/env python
# coding: utf-8

# 
# We noted that any divisor of $(p_m\#)^n$ will have the form $p_1^{a_1}p_2^{a_2} \dots p_m^{a_m}$.
# 
# So if $a \vert b \vert p_m\#^n$, let $a = p_1^{a_1}p_2^{a_2} \dots p_n^{a_m}$ and $b = p_1^{b_1}p_2^{b_2} \dots p_m^{b_m}$; then 
# 
# $$
# \displaystyle{
#     a \vert b \iff \forall_{1 \leq i \leq m} a_i \leq b_i
# }
# $$
# 
# Since $b \vert p_m\#^n \implies \forall_{1 \leq i \leq m} b_i \leq n$, that means we have $n$ pair $a_i, b_i$ to choose, provided that $\forall_{1 \leq i \leq m} a_i \leq b_i$ and that they are not all the same.
# 
# How many ways are there to pick two numbers $a, b$ such that $0 <= a <= b <= n$? 
# 
# If $a = b$, then there are $n + 1$ ways. If $a < b$, then we are picking an unordered pair of numbers, so there are $\binom{n + 1}{2}$ ways.
# 
# In total, that's $\frac{n(n + 1)}{2} + n + 1 = \frac{(n + 1)(n + 2)}{2}$ pairs.
# 
# Now we repeat this against $m$ possible values $a_1, b_1$ to $a_m, b_m$ for $\left(\frac{(n + 1)(n + 2)}{2}\right)^m$ possible tuples.
# 
# But wait! We also need cases where all $a_i, b_i$ are the same. So we need to subtract the potential $(n + 1)^m$ values (the reason is that there are $(n + 1)$ possible $0 \leq a_i \leq n$):

# In[10]:


def count(n: int) -> int:
    t = 0
    for i in range(n + 1):
        for j in range(i + 1):
            t += 1
    return t

count(10)


# In[ ]:




