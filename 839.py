#!/usr/bin/env python
# coding: utf-8

# In[3]:


import math
import numpy as np


# In[4]:


s0 = 290797
m = 50515093
l = [s0]
n = 5
for _ in range(n - 1):
    l.append(l[-1] * l[-1] % m)
l


# In[5]:


l == list(sorted(l))


# In[6]:


def beans(n: int) -> list[int]:
    s0 = 290797
    m = 50515093
    l = [s0]
    for _ in range(n - 1):
        l.append(l[-1] * l[-1] % m)
    return l
beans(5)


# In[7]:


beans(6)


# In[23]:


import math


def stupid_sort_steps(l: list[int]) -> int:
    n = len(l)
    t = 0
    sorted_flag = False

    while not sorted_flag:  # Repeat until the list is sorted
        sorted_flag = True
        for i in range(n - 1):
            if l[i] > l[i + 1]:
                k = math.ceil((l[i] - l[i + 1]) / 2)
                l[i] -= k
                l[i + 1] += k
                t += k
                sorted_flag = False  # List wasn't sorted, so we continue
    print(l)
    return t


# Example input
l = [290797, 629527, 13339144, 15552512, 17939732, 3034546]
print(stupid_sort_steps(l))  # Should output the correct adjustment count


# In[25]:


def beans(n: int) -> list[int]:
    s0 = 290797
    m = 50515093
    l = [s0]
    for _ in range(n - 1):
        l.append(l[-1] * l[-1] % m)
    return l


def B(n: int) -> int:
    l = beans(n)
    # print(l)
    return stupid_sort_steps(l)

print(B(1000))


# In[18]:





# In[ ]:




