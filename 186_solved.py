#!/usr/bin/env python
# coding: utf-8

# In[31]:


from __future__ import annotations
class DSU:
    def __init__(self, n: int) -> None:
        self.n = n
        self.parent = [i for i in range(n + 1)]
        self.size = [1 for i in range(n + 1)]

    def find_set(self, v: int) -> int:
        if v == self.parent[v]: return v
        p = self.find_set(self.parent[v])
        self.parent[v] = p
        return p

    def union_sets(self, a: int, b: int) -> None:
        a = self.find_set(a)
        b = self.find_set(b)
        if a != b:
            if self.size[a] < self.size[b]:
                a, b = b, a
            self.parent[b] = a
            self.size[a] += self.size[b]

    def get_size(self, n: int) -> int:
        return self.size[self.find_set(n)]



# In[32]:


# from __future__ import annotations
from functools import cache

class LFGenerator:
    def __init__(self) -> None:
        self.n = 0
        self.M = 10 ** 6

    @cache
    def S(self, n: int) -> int:
        if n < 1: return 0
        elif 1 <= n <= 55:
            return (100003 - 200003 * n + 300007 * pow(n, 3, self.M)) % self.M
        else: return (self.S(n - 24) + self.S(n - 55)) % self.M

    def generate_record(self) -> tuple[int, int]:
        self.n += 1
        return (self.S(self.n * 2 - 1), self.S(self.n * 2))

    def reset(self) -> None:
        self.n = 0


# In[33]:


lfg = LFGenerator()
while True:
    a = lfg.generate_record()
    if 524287 in a: 
        print(lfg.n)
        break


# In[34]:


lfg.reset()
dsu = DSU(999999)
t = 0
while dsu.get_size(524287) < 990000:
    a, b = lfg.generate_record()

    if a != b:
        t += 1
        dsu.union_sets(a, b)
    # if t % 10 == 0:
    #     print(t, a, b)    
    #     print(f"Size: {dsu.get_size(524287)}")
t


# In[35]:


for i in range(56, 100):
    print(i, lfg.S(i))


# In[36]:


from collections import deque
class LFGeneratorAlt:
    def __init__(self) -> None:
        self.M = 10 ** 6
        self.n = 0
        self.deque: deque[int] = deque([]) 

    def get(self) -> int:
        # S(32) => S(31)
        # S(1) => S(0)
        self.n += 1
        if 1 <= self.n <= 55:
            a = (100003 - 200003 * self.n + 300007 * pow(self.n, 3, self.M)) % self.M
            self.deque.append(a)
            return a
        a = (self.deque[0] + self.deque[31]) % self.M
        self.deque.popleft()
        self.deque.append(a)
        return a

    def generate_record(self) -> tuple[int, int]:
        a = self.get()
        b = self.get()
        return (a, b)

    def reset(self) -> None:
        self.n = 0
        self.deque.clear()

lfg = LFGeneratorAlt()
lfg.generate_record()


# In[37]:


lfg.reset()
dsu = DSU(999999)
t = 0
while dsu.get_size(524287) < 990000:
    a, b = lfg.generate_record()

    if a != b:
        t += 1
        dsu.union_sets(a, b)
t


# In[ ]:




