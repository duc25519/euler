#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[2]:


l = [line.strip("\n").strip() for line in open("./0079_keylog.txt", "r")]
l


# ALgorithm: For this problem we simply construct the [shortest supersequence](https://en.wikipedia.org/wiki/Shortest_common_supersequence) of the digits that are available in the list. 
# 
# All the strings are unique so we can throw everything into a set, and do a sort based on position

# In[3]:


def comp(a: str, b: str) -> int:
    for line in l:
        if a in line and b in line:
            return line.index(a) - line.index(b)



# In[4]:


# make a set
s = ""
for line in l:
    for i in line:
        if i not in s:
            s += i
print(s)


# In[5]:


from functools import cmp_to_key
v = sorted(s, key = cmp_to_key(comp))
s = "".join(v)
print(s)


# In[6]:


def is_subsequence(t: str, s: str) -> bool:
    a = 0
    n = len(t)
    if n == 0: return True
    for i in s:
        if i == t[a]: 
            a += 1
        if a == n:
            return True
    return False

is_subsequence("198", "139870")


# In[7]:


all([is_subsequence(i, s) for i in l])


# In[ ]:




