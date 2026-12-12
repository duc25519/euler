#!/usr/bin/env python
# coding: utf-8

# We note that the problem corresponds to the sequence https://oeis.org/A003313
# 
# Table of first 10k values: https://oeis.org/A003313/b003313.txt

# In[2]:


t = 0
with open("b003313.txt") as file:
    for line in file:
        idx, val = map(int, line.strip('\n').split())
        if idx > 200:
            break
        t += val
t


# In[ ]:




