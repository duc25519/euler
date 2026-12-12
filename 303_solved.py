#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# Algorithm: Just No. I refuse to document any of this nonsense.

# In[2]:


# 1st layer of preprocess: sample multiples + using the integers themselves
import itertools
l = [0 for i in range(10001)]
d = {9: 12222, 90: 122220, 99: 1122222222, 990: 11222222220, 999: 111222222222222,
     9990: 1112222222222220, 9999: 11112222222222222222, 99990: 111122222222222222220}
lindex = 1
rindex = len(l) - 1
r0 = len(l) - 1


# In[3]:


# hardcode 1: resolve some special multiples of 9...99
for i in d:
    for j in range(1, 11):
        if i * j < len(l) and d[i] % (i * j) == 0:
            l[i * j] = d[i]



# In[4]:


# hardcode layer 2: resolve the numbers themselves

def is_012(n: int) -> int:
    while n > 0:
        if n % 10 > 2:
            return False
        n //= 10

for i in range(1, len(l)):
    if is_012(i):
        l[i] = i



# In[5]:


# next layer: multiples of 999
for j in range(999, 10 ** 4, 999):
    l[j] = 10 ** 17
for i in itertools.combinations(range(15), 3):
    k = [2 for _ in range(15)]
    for j in i:
        k[j] = 1
    n = int("".join(str(j) for j in k))
    for j in range(999, 10 ** 4, 999):
        if j % 5 == 0:
            a = "".join(list(sorted(str(n))))
            l[j] = int(a + "0")
        else:
            if n % j == 0:
                l[j] = min(l[j], n)
for j in range(999, 10 ** 4, 999):
    print(j, l[j])


# In[6]:


x = set([])
# remaining, should take care of most ints
r0 = l.count(0) - 1
lindex = 1
rindex = len(l) - 1
for i in itertools.product(range(3), repeat=15):
    s = "".join([str(j) for j in i]).lstrip('0')

    n = int(s if len(s) > 0 else 0)
    for j in range(lindex, rindex + 1):
        if n % j == 0:
            if l[j] == 0:
                l[j] = n
                r0 -= 1
            if n // j < len(l) and l[n // j] == 0:
                l[n // j] = n
                r0 -= 1
    while lindex < len(l) and l[lindex] != 0:
        lindex += 1
    while rindex > 0 and l[rindex] != 0 :
        rindex -= 1
    if (lindex, rindex) not in x:
        print(lindex, rindex)
        x.add((lindex, rindex))
print(l[1:100])
print(l.count(0))
z = [l[i] // i for i in range(1, len(l))]
# print(z)
print(max(z), sum(z))


# In[7]:


[i for i in range(len(l)) if l[i] == 0]


# In[8]:


# verify
for i in range(1, len(l)):
    if not (l[i] > 0 and l[i] % i == 0):
        print(f"ERROR AT {i}")


# In[9]:


sum(l[i] // i for i in range(1, 100))
print(l[:100])


# In[10]:


print(sum(z))


# In[11]:


z.index(max(z))


# In[ ]:




