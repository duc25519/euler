#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def sum_with_mask(n: int, l: list[int]) -> int:
    t = 0
    i = len(l) - 1
    while i >= 0 and n > 0:
        if n % 2 == 1: t += l[i]
        n //= 2
        i -= 1
    return t

sum_with_mask(int("0b1001", 2), [1, 2, 4, 8])


# In[ ]:


def popcount(n: int) -> int:
    t = 0
    while n > 0:
        t += n % 2
        n //= 2
    return t 

popcount(int("0b111100011", 2))


# In[ ]:


def is_special_sumset(l: list[int]) -> int:
    # returns sum(l) if special, -1 otherwise
    d: dict[int, dict[int, int]] = {}
    n = len(l)
    m = int(2 ** n - 1)
    s = m
    while s > 0:
        p = popcount(s)    
        c = sum_with_mask(s, l)
        if d.get(p) is None:
            d[p] = {}
        d[p][s] = c
        s = (s - 1) & m

    # sets with more elemenst have higher sums
    z = len(d)
    # print(z)
    for i in range(1, z):
        a = max(d[i].values())
        b = min(d[i + 1].values())
        if a >= b: 
            return -1

    # no two set have the same sums
    for i in range(1, z + 1):
        q = list(d[i].values())
        r = len(set(q))
        if len(q) != r:
            return -1
    return sum(l)
is_special_sumset([157, 150, 164, 119, 79, 159, 161, 139, 158])



# In[ ]:


t = 0
with open("./0105_sets.txt") as file:
    for line in file:
        l = list(map(int, line.split(",")))
        v=  is_special_sumset(l)
        if v != -1: t += v
t


# In[ ]:




