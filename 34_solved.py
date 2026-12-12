#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# I genuinely don't know how did I do this problem, think I just iterated over the numbers

# In[5]:


v = [math.factorial(i) for i in range(10)]
t = 0
for i in range(3, 10 ** 5):
    s = sum([v[int(j)] for j in str(i)])
    if s == i:
        # print(s)
        t += s
print(t)


# In[ ]:




