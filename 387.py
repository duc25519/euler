#!/usr/bin/env python
# coding: utf-8

# In[5]:


from __future__ import annotations
from collections import deque

def sum_of_digits(n: int) -> int:
    t = 0
    while n > 0:
        t += n % 10
        n //= 10
    return t

# we do dfs
def right_truncable_harshad_search(n: int, k: int) -> set[int]:
    assert n < 10
    s: set[int] = set()
    s.add(n)
    d = deque([n])
    while len(d) > 0:
        a = d.popleft()
        if a % sum_of_digits(a) == 0:
            s.add(a)
            if a * 10 < 10 ** k:
                for i in range(10):
                    d.append(10 * a + i)
    return s 

def rt_harshad_search_full(k: int) -> set[int]:
    t = set()
    for i in range(1, 10):
        t = t.union(right_truncable_harshad_search(i, k))
    return t
s = rt_harshad_search_full(4)
for i in s:
    print(i)



# In[ ]:


from sympy.ntheory import isprime

t = 0
for i in s:
    a, b = divmod(i, sum_of_digits(i)) if sum_of_digits(i) > 0 else (-1, -1)
    if isprime(a):
        for j in [1, 3, 7, 9]:
            k = 10 * i + j
            if k < 10 ** 4 and isprime(k):
                print(k)
                t += k
t



# In[12]:


s = rt_harshad_search_full(14)


# In[13]:


from sympy.ntheory import isprime

t = 0
for i in s:
    a, b = divmod(i, sum_of_digits(i)) if sum_of_digits(i) > 0 else (-1, -1)
    if isprime(a):
        for j in [1, 3, 7, 9]:
            k = 10 * i + j
            if k < 10 ** 14 and isprime(k):
                print(k)
                t += k
t



# In[ ]:




