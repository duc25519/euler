#!/usr/bin/env python
# coding: utf-8

# In[9]:


def icbrt(y: int) -> int:
    """ Integer square root (binary search) """
    L = 0                   # lower bound of the square root
    R = y + 1               # upper bound of the square root

    while (L != R - 1):
        M = (L + R) // 2    # midpoint to test
        if (M * M * M <= y):
            L = M
        else:
            R = M

    return L

def is_cube(n: int) -> bool:
    a = icbrt(n)
    return a * a * a == n

icbrt(27)


# In[12]:


import itertools
def count_cube_permutations(n: int) -> int:
    s = set()
    for i in itertools.permutations(str(n)):
        z = int("".join(i))
        if is_cube(z): 
            s.add(z)
    return len(s)

count_cube_permutations(345 ** 3)


# In[19]:


d = {}
i = 1
while True:
    s = str(i ** 3)
    z = "".join(sorted(s))
    if d.get(z) is None:
        d[z] = [i]
    else:
        d[z].append(i)
        if len(d[z]) == 5:
            print(min(d[z]))
            break
    i += 1


# In[23]:


for i in filter(lambda x: len(d[x]) >= 3, d):
    print(i, d[i])


# In[24]:


5027 ** 3


# In[ ]:




