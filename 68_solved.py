#!/usr/bin/env python
# coding: utf-8

# Algorithm: You can see that in each figure, there is the "ring" (the vertices that form the polygon) and the "outsides" (the vertices outside). Each magic $n$-gon ring has $n$ vertices in the ring and $n$ outside vertices for a total of $2n$ points. Let the ring vertices marked as $0, 1, \dots, n - 1$ and the outside vertices marked as $n, n + 1, \dots, 2n - 1$. Then each "line" corresponds to one "outside" vertice, and in particular, we can associate lines as follows:
# 
# $$
# n <=> 0 <=> 1 \\
# (n + 1) <=> 1 <=> 2 \\
# \vdots \\
# (2n - 1) <=> (n - 1) <=> 0
# $$
# 
# Note that the reason the $0$ indexing is used is to easily note that every outside point $a$ is associated with the line $a <=> a - n <=> (a - n + 1) \mod n$. 

# In[8]:


from __future__ import annotations

def is_single_element(s: set[int]) -> int:
    # return the only element if s only has one, else -1
    return next(iter(s)) if len(s) == 1 else -1

def is_valid_ring(l: list[int]) -> tuple[str, int]:
    n = len(l) // 2
    s = set()
    z = []

    valid_min = (l[n] == min(l[n:]))

    for i in range(n):
        a = i + n
        s.add(l[a] + l[i] + l[(i + 1) % n])
        z.append(f"{l[a]}{l[i]}{l[(i + 1) % n]}")
    return (
        "".join(z), is_single_element(s) if valid_min else -1
    )

is_valid_ring([3, 2, 1, 4, 6, 5])


# In[9]:


import itertools
t = 0
for i in itertools.permutations(list(range(1, 7))):
    a = is_valid_ring(list(i))
    if a[1] != -1:
        print(a)
        t = max(t, int(a[0]))
t


# In[10]:


t = 0
for i in itertools.permutations(list(range(1, 11))):
    a = is_valid_ring(list(i))
    if a[1] != -1:
        print(a)
        t = max(t, int(a[0]))
t


# In[11]:


t = 0
for i in [
    ('6357528249411013', 14),
('24105101817673934', 16),
('6531031914842725', 14),
('2594936378711015', 16),
('16103104548782926', 17),
('27858434106101917', 17),
('28797161103104548', 17),
('18102107379496568', 19),
('2951051817673439', 16),
('21049436378715110', 16),
('11069627285843410', 17),
('11085864693972710', 19)]:
    if len(i[0]) == 16:
        t=  max(t, int(i[0]))
t    


# 
