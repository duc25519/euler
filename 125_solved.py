#!/usr/bin/env python
# coding: utf-8

# Algorithm: prefix sum + brute force

# In[7]:


from itertools import accumulate

# squares bounded above by 10^8 0> max is 10^4
l = [i * i for i in range(0, 10 ** 4 + 1)]

# prefix sum
p = list(accumulate(l))

p


# In[12]:


s = set()

def is_palindrome(n: int) -> bool:
    z = str(n)
    return z == z[::-1]

for i in range(len(p)):
    for j in range(i + 1, len(p)):
        if is_palindrome(p[j] - p[i - 1]):
            s.add(p[j] - p[i - 1])

len(s)


# In[13]:


v = [i for i in s if i < 1000]
print(v)
print(len(v))
sum(v)


# In[ ]:


v = [i for i in s if i < 10 ** 8]
print(v)
print(len(v))
sum(v)


# 
