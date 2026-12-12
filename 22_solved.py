#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: just do what the statement says lol

# In[6]:


file = open("0022_names.txt", "r")
z = file.read().split(",")
# read the names
z = [i[1:-1] for i in z]
z


# In[15]:


# do the thing
t = 0
s = list(sorted(z))
for i, v in enumerate(s):
    # everything uses zero index
    a = 0
    for j in v:
        # print(j)
        a += (ord(j) - ord('A')) + 1
    t += a * (i + 1)
print(t)


# In[ ]:




