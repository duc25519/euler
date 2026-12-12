#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import math
import numpy as np


# Algorithm: yeah just brute force a few of these number and hope the odd numbers doesn't divide it lmao

# In[12]:


def nondivisible_tribonacci(n: int) -> bool:
    l = [1, 1, 1]
    d = {1: 3}
    while True:
        a = (l[-1] + l[-2] + l[-3]) % n
        if a == 0:
            return False
        else:
            l.append(a)
            if d.get(a) is None:
                d[a] = 1
            else:
                return True

nondivisible_tribonacci(287)


# In[15]:


# generate some elements of the tribonacci
l = [1, 1, 1]
for _ in range(10 ** 5):
    l.append(l[-1] + l[-2] + l[-3])

def nondivisible_tribonacci_partial(n: int) -> bool:
    global l
    for i in l:
        if i % n == 0:
            return False
    return True

nondivisible_tribonacci_partial(27)


# In[16]:


t = 124
i = 25
while t > 0:
    i += 2
    if nondivisible_tribonacci_partial(i):
        t -= 1
print(i)


# In[ ]:




