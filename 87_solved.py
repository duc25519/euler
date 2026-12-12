#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Algorithm: make a list of prime square, cubes, fourth powers, then iterate over them, ez

# In[2]:


def small_miller_rabin(n: int) -> bool:
    p = [2, 3, 5, 7, 11, 13, 17, 19]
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


# In[4]:


p = [i for i in range(2, 10000) if small_miller_rabin(i)]


# In[17]:


n = 5 * 10 ** 7
p2 = []
for i in p:
    if i * i <= n: p2.append(i * i)
    else: break

p3 = []
for i in p:
    if i * i * i <= n: p3.append(i * i * i)
    else: break

p4 = []
for i in p:
    if i * i * i * i <= n: p4.append(i * i * i * i)
    else: break




# In[18]:


len(p4)


# In[19]:


len(p2) * len(p3) * len(p4)


# In[20]:


p2


# In[22]:


s = set()
n = 5 * 10 ** 7
for i in p2:
    for j in p3:
        if i + j > n: break
        for k in p4:
            a = i + j + k
            if a >= n: break
            else: s.add(a)
for i in s:
    print(i)
print(len(s))


# In[23]:


len(s)


# In[ ]:




