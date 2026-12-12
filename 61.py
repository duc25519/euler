#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import Callable, List 

def generate_4_digit_figure(P: Callable[[int], int]) -> List[int]:
    l = []
    n = 0
    while P(n) < 10 ** 4:
        z = P(n)
        if 10 ** 3 <= z < 10 ** 4: l.append(z)
        n += 1
    return l

generate_4_digit_figure(lambda n: n * (n + 1) // 2)


# In[4]:


triangle = generate_4_digit_figure(lambda n: n * (n + 1) // 2)
square = generate_4_digit_figure(lambda n: n * n)
pentangonal = generate_4_digit_figure(lambda n: n * (3 * n - 1) // 2)
hexagonal = generate_4_digit_figure(lambda n: n * (2 * n - 1))
heptagonal = generate_4_digit_figure(lambda n: n * (5 * n - 3) // 2)
octagonal = generate_4_digit_figure(lambda n: n * (3 * n - 2))


# In[5]:


for shape in [triangle, square, pentangonal, hexagonal, heptagonal, octagonal]:
    print(len(shape))


# In[7]:


def cyclic_4(l: List[int]) -> bool:

    if any([i < 10 ** 3 or i > 10 ** 4 for i in l]): return False
    n = len(l)
    for i in range(n):
        a = l[i] % 100 # last 2 digit
        b = l[(i + 1) % n] // 100 # first 2 digit of next number
        if a != b: return False
    return True

cyclic_4([8128, 2882, 8281])


# In[8]:


import itertools
z = []
for i in itertools.product(triangle, square, pentangonal, hexagonal, heptagonal, octagonal):
    v = list(i)
    if cyclic_4(v):
        z = v.copy()
        break
z


# In[9]:


i


# In[10]:


for i in [triangle, square, pentangonal, hexagonal, heptagonal, octagonal]:
    if any([j % 100 == 99 for j in i]):
        print(i)


# Note that all the numbers are 4-digit.

# In[ ]:


def search_prefix: 

def search_cyclic(l: List[List[int]])

