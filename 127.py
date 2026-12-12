#!/usr/bin/env python
# coding: utf-8

# In[1]:


from math import gcd

t = 0
with open("./triples_below_1018_revised/triples_below_1018_revised") as file:
    for line in file:
        c, a = map(int, line.strip('\n').split())
        b = c - a
        if a < b and gcd(a, b) == gcd(b, c) == gcd(a, c) == 1:
            t += c
        elif c >= 120000: break
t


# In[ ]:




