#!/usr/bin/env python
# coding: utf-8

# In[2]:


import math
def A(n: int) -> int:
    assert math.gcd(n, 10) == 1
    r = 1
    t = 1
    while r != 0:
        r = (10 * r + 1) % n
        t += 1
    return t

A(7)


# In[3]:


def isprime(n: int) -> bool:
    if n < 2: return False
    elif 2 <= n <= 3: return True
    else:
        if n % 2 == 0 or n % 3 == 0: return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0: 
                return False
            i += 6
        return True

isprime(101)


# In[4]:


l = []

a = 80

while len(l) < 25:
    a += 10
    for i in [a + 1, a + 3, a + 7, a + 9]:
        if not isprime(i) and (i - 1) % A(i) == 0:
            print(i)
            l.append(i)
l


# In[6]:


sum(l[:25])


# In[ ]:




