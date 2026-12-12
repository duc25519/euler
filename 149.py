#!/usr/bin/env python
# coding: utf-8

# In[1]:


import functools
import math


# Algorithm: do a giant search YEP

# In[2]:


@functools.cache
def s(k: int) -> int:
    if 1 <= k <= 55: 
        return (100003 - 200003 * k + 300007 * (k ** 3)) % (10 ** 6) - (5 * 10 ** 5)
    else:
        return (s(k - 24) + s(k - 55) + 10 ** 6) % (10 ** 6) - (5 * 10 ** 5)


# In[3]:


s(10)


# In[4]:


s(100)


# In[20]:


from typing import List, Tuple
import itertools

def max_adj_sum(l: List[List[int]], v: int = 1) -> int:
    m = len(l)
    n = len(l[0])
    assert m == n
    t = -(math.factorial(100))
    dir: List[Tuple[int, int]] = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for i, j in itertools.product(range(n), repeat=2):
        # started searching for i, j
        x, y = i, j
        px, py = x, y
        for dx, dy in dir:
            x, y = px, py
            z = 0
            while 0 <= x < n and 0 <= y < m:
                z += l[x][y]
                x += dx
                y += dy
                # if 
                if z > t:
                    print(f"New Max z = {z} found at (x, y) = {(px, py)}, dir = {(dx, dy)}")
                    t = z


    return t

max_adj_sum([[-2, 5, 3, 2], [9, -6, 5, 1], [3, 2, 7, 3], [1, 8, -4, 8]])


# In[21]:


n = 2000
l = [[0 for i in range(n)] for j in range(n)]
for i in range(n * n):
    l[i // n][i % n] = s(i + 1)
print(max_adj_sum(l, 10))


# In[ ]:




