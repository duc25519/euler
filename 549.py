#!/usr/bin/env python
# coding: utf-8

# In[2]:


# idk just brute force it out
def s_bruteforce(n: int) -> int:
    t = 1
    i = 1
    while True:
        i += 1
        t = (t * i) % n
        if t == 0: return i

s_bruteforce(10)


# In[3]:


for i in range(2, 1001):
    print(i, s_bruteforce(i))


# In[ ]:




