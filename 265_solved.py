#!/usr/bin/env python
# coding: utf-8

# Algorithm: brute force lol

# In[4]:


# ok that's pretty easy, just bruteforce

import math
def check_unique(s: str) -> bool:
    l = len(s)
    n: int = int(math.log2(l))
    z = set()
    # check if all is unique
    for i, v in enumerate(s):
        # binary
        x = "0b"
        for j in range(n):
            x += s[(i + j) % l]
        a = int(x, base=2)
        if a not in z: z.add(a)
        else: return False
    return True

print(check_unique("00010111"))
print(check_unique("00010110"))


# Ignoring rotations -> start with $N$ zeros. I think this cuts down the search space a lot. So for $S(N)$ you would have to search $2^{2^N}$ strings, but starting with $N$ zeros means we only include $\frac{1}{2^N}$ of the search space, so you search for $2^{2^N - N}$ values

# In[8]:


import itertools
def S(n: int) -> int:
    v = 2 ** n - n
    t  = 0
    for i in itertools.product(["0", "1"], repeat=v):
        s = ("0" * n) + "".join(i)
        if check_unique(s):
            print(f"Valid: {s}")
            t += int("0b" + s, base=2)
    return t

S(3)


# In[9]:


S(5)


# In[ ]:




