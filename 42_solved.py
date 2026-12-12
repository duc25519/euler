#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


# read cells the exact same way
fi = open("0042_words.txt", "r")
s = fi.readline().split(",")
s


# In[3]:


s = [i[1:-1] for i in s]
s


# In[5]:


# encode... 
l = [i * (i + 1) // 2 for i in range(1000)]

def encode(s: str) -> int:
    return sum([ord(i) - ord('A') + 1 for i in s])

encode("SKY")


# In[6]:


z = 0
for i in s:
    if encode(i) in l:
        z += 1
z


# In[ ]:




