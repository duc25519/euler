#!/usr/bin/env python
# coding: utf-8

# Idea: if $2^n = 123\dots$, then $123000\dots000 \leq 2^n < 124\dots000 \implies 123 \times 10^x \leq 2^n < 124 \times 10^x$
# 
# Taking `log2`s:
# 
# $$
# \log_2(123) + \log_2\left(10^x\right) \leq n \leq \log_2(124) + \log_2\left(10^x\right) \\
# \implies \log_2(123) + x \log_2(10) \leq n \leq \log_2(124) + x\log_2(10)
# $$
# 
# and we search for values of $n$ satisfying it, for $x = 1, 2, 3, \dots$. Of course, finding any result of $n$ is marked.
# 
# 

# In[9]:


from math import log2, ceil
def log_helper(a: int, b: int) -> float:
    # evaluates log2(a * 10 ** b) = log2(a) + log2(10 ** b) = log2(a) + b * log2(10)
    return log2(a) + b * log2(10)

def p(L: int, n: int, debug: bool = True) -> int:
    z = 0
    c = L + 1
    t = 0
    r = 0
    while t < n:
        # first, we check the distance between the log2 of c and L
        x = log_helper(L, z)
        y = log_helper(c, z)
        assert x <= y 
        v = ceil(x)
        if v <= y:
            t += 1
            if debug: print(f"Found n = {t}, p = {int(v)}")
            if t == n:
                r = int(v)
                break
        # increase the search spcace
        z += 1
    return r

p(12, 2)



# In[10]:


p(123, 45)


# In[12]:


p(123, 678910, False)


# In[ ]:




