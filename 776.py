#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[4]:


def sum_of_digits(n: int) -> int:
    return sum([int(i) for i in str(n)])

def div_sum_of_digits(n: int) -> tuple[int, int]:
    t: int = sum_of_digits(n)
    return (n // t, n % t)

for i in range(1, 124):
    print(i, div_sum_of_digits(i))


# In[ ]:




