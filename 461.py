#!/usr/bin/env python
# coding: utf-8

# attempt: https://en.wikipedia.org/wiki/Luus%E2%80%93Jaakola

# In[1]:


import numpy as np
import math 

# example
n = 200
k_div_n = math.log(math.pi + 1)
k_max = int(math.ceil(k_div_n * n))
f = np.exp(np.arange(k_max) / n) - 1

m = len(f) # max value for search
print(len(f))


# In[2]:


d = {}

import itertools
for i in itertools.combinations(range(m), 2):
    d[i] = f[i[0]] + f[i[1]]

# sort
d = {i: d[i] for i in sorted(d, key=lambda x: d[x])}
d


# In[3]:


d[(6, 75)] + d[(89, 226)]


# In[4]:


# we create an index for d?

l = [(k, v) for i, (k, v) in enumerate(d.items())]
l


# In[5]:


from bisect import bisect_left
a = bisect_left(l, np.float64(0.04), key=lambda x: x[1])
print(a, l[a])


# In[7]:


# SEARCH

t = float("inf")
for i in l:
    a, b = i[0]
    v = i[1]
    # search
    idx = bisect_left(l, np.pi - v, key=lambda x: x[1])
    c, d = l[idx][0]
    x = l[idx][1]
    if np.abs((v + x) - np.pi) < t:
        print(f"Found {a}, {b}, {c}, {d}, dist = {np.abs((v + x) - np.pi)}, g = {a*a + b*b + c*c + d*d}")
        t = np.abs((v + x) - np.pi)

    # try again with a smaller value
    c, d = l[idx - 1][0]
    x = l[idx - 1][1]
    if np.abs((v + x) - np.pi) < t:
        print(f"Found {a}, {b}, {c}, {d}, dist = {np.abs((v + x) - np.pi)}, g = {a*a + b*b + c*c + d*d}")
        t = np.abs((v + x) - np.pi)




# Works with $n = 200$, now try with $n = 10000$...

# In[ ]:


# example
n = 10000
k_div_n = math.log(math.pi + 1)
k_max = int(math.ceil(k_div_n * n))
f = np.exp(np.arange(k_max) / n) - 1

m = len(f) # max value for search
print(len(f))

d = {}

for i in itertools.combinations(range(m), 2):
    d[i] = f[i[0]] + f[i[1]]

# sort
d = {i: d[i] for i in sorted(d, key=lambda x: d[x])}


# SEARCH

t = float("inf")
for i in l:
    a, b = i[0]
    v = i[1]
    # search
    idx = bisect_left(l, np.pi - v, key=lambda x: x[1])
    c, d = l[idx][0]
    x = l[idx][1]
    if np.abs((v + x) - np.pi) < t:
        print(f"Found {a}, {b}, {c}, {d}, dist = {np.abs((v + x) - np.pi)}, g = {math.hypot(a, b, c, d)}")
        t = np.abs((v + x) - np.pi)

    # try again with a smaller value
    c, d = l[idx - 1][0]
    x = l[idx - 1][1]
    if np.abs((v + x) - np.pi) < t:
        print(f"Found {a}, {b}, {c}, {d}, dist = {np.abs((v + x) - np.pi)}, g = {math.hypot(a, b, c, d)}")
        t = np.abs((v + x) - np.pi)




# Turns out we need a different search strategy. We note that we can the sum $f(a) + f(b) + f(c) + f(d)$ can be split into  $(f(a) + f(b)) + (f(c)  + f(d))$, but wouldn't this split add more search time?

# In[ ]:




