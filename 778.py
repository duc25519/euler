#!/usr/bin/env python
# coding: utf-8

# In[5]:


import itertools
from typing import Iterable
def product(l: Iterable[int]) -> int:
    t = 1
    for i in l:
        t = t *  i % 10
    return t

a = 0
for i in itertools.product(range(7 + 1), repeat=2):
    z = product(list(i))
    print(i, product(i))
    a += z
a


# In[ ]:




