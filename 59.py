#!/usr/bin/env python
# coding: utf-8

# In[1]:


import itertools

for i in itertools.product(range(ord('a'), ord('z') + 1), repeat=3):
    z = "".join(chr(j) for j in i)
    print(z)


# In[4]:


def decode(l: list[int], p: list[int]) -> list[int]:
    z = len(p)
    return [
        v ^ p[i % len(p)] for (i, v) in enumerate(l)
    ]

with open("0059_cipher.txt", "r") as file:
    l = list(map(int, file.read().strip('\n').strip().split(',') ))
len(l)


# In[9]:


sample = l[:100]

for i in itertools.product(range(ord('a'), ord('z') + 1), repeat=3):
    # z = "".join(chr(j) for j in i)
    z = "".join([chr(j) for j in decode(sample, i)])
    # hail mary
    if "the" in z.lower():
        print(i, z)


# In[11]:


z = "".join([chr(j) for j in decode(l, [101, 120, 112])])
print(z)


# In[12]:


sum(ord(i) for i in z)


# In[ ]:




