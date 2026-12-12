#!/usr/bin/env python
# coding: utf-8

# In[10]:


from math import isqrt

def is_square(n: int) -> int:
    a = isqrt(n)
    return a if a * a == n else -1

def is_palin(n: int) -> int:
    s = str(n)
    l = len(s)
    for i in range(l // 2):
        if s[i] != s[l - i - 1]:
            return False
    return True

def count_sum(n: int) -> int:
    t = 0
    i = 2
    while i * i * i < n:
        z = n - i * i * i
        if is_square(z) != -1:
            t += 1
        i += 1
    return t

count_sum(5229225)


# In[12]:


i = 0
t = 0
z = 0
while z < 5:
    i += 1
    if is_palin(i) and count_sum(i) == 4:
        z += 1
        t += i
        print(i)

t

