#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: We can approximate $\displaystyle{\frac{3}{7}}$ by the fraction $\displaystyle{\frac{ \left\lfloor \frac{3n}{7} \right\rfloor}{n}}$ with $7 \ \not| \ n$, otherwise it's just going to reduce to $\displaystyle{\frac{3}{7}}$ again. So we run from $1$ to $1000000$, noting the numbers that are not divisible by $7$ and try to approximate that

# In[12]:


f = float("inf")
idx = 0
for i in range(1, 10 ** 6):
    if i % 7 != 0:
        t = (i * 3 // 7) # turns out it's best to multiply before divide
        if abs(3 / 7 - t / i) < f:
            f = abs(3 / 7 - t / i)
            idx = t # numerator
print(f)
idx 


# In[ ]:




