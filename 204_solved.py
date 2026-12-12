#!/usr/bin/env python
# coding: utf-8

# I genuinely don't know how tf I solved this

# In[1]:


import math


# In[4]:


def small_miller_rabin(n: int) -> bool:
    if n < 2: return False
    elif 2 <= n <= 3: return True 
    p = [2, 3, 5, 7]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in p:
        if n == i:
            return True
        elif n % i == 0:
            return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1:
                return False
            x = y
        if y != 1:
            return False
    return True


small_miller_rabin(10 ** 9 + 7)


# In[5]:


l = [i for i in range(100) if small_miller_rabin(i)]
l


# In[6]:


s = set()
s.add(1)


# In[8]:


for i in range(2, 10 ** 9):
    t = i
    for j in l:
        while t % j == 0:
            t //= j
            if t in s:
                s.add(i)
                break
print(len(s))


# In[ ]:




