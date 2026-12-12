#!/usr/bin/env python
# coding: utf-8

# In[13]:


from itertools import product
from typing import Generator
def insert_plus_signs(s: str) -> Generator[str]:
    l = list(s[:-1])
    n = len(l)
    for i in product(["+", ""], repeat=n):
        x = ""
        for a, b in zip(l, i):
            x += (a + b)
        x += s[-1]
        yield x

def eval_plus_signs(x: str) -> int:
    def strip_zero(s: str) -> int:
        a = s.lstrip("0")
        return 0 if len(a) == 0 else int(a)
    l = [int(i) for i in x.split("+")]
    # print(l)
    return sum(l)

for i in insert_plus_signs("123"):
    print(i, eval_plus_signs(i))


# In[15]:


t = 0
for i in range(10 ** 6 + 1):
    s = str(i * i)
    for j in insert_plus_signs(s):
        if eval_plus_signs(j) == i:
            print(f"Found i * i = {s}, {j} = {i}")
            t += int(s)
            break # prevent adding multiple 
t


# In[16]:


t - 1


# In[ ]:




