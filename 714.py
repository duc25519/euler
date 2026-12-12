#!/usr/bin/env python
# coding: utf-8

# In[9]:


def is_duodigit(n: int) -> bool:
    if n < 100: return True
    d = {}
    for i in str(n):
        if d.get(int(i)) is None: d[int(i)] = 1
        else: d[int(i)] += 1
    return len(d) <= 2

is_duodigit(23)


# In[10]:


def smallest_duodigit_multiple(n: int) -> int:
    i = 1
    while True:
        if is_duodigit(n * i):
            return n * i 
        i += 1

def smallest_duodigit_multiple_ratio(n: int):
    i = 1
    while True:
        if is_duodigit(n * i):
            return i 
        i += 1

smallest_duodigit_multiple_ratio(102)


# In[11]:


t = 0
for i in range(1, 151):
    z = smallest_duodigit_multiple_ratio(i)
    print(i, z, i * z)
    t += i * z 

t


# In[12]:


import itertools
a = itertools.product(range(3), repeat=2)
print(next(a))


# In[13]:


import itertools
a = itertools.product(range(3), repeat=2)
print(next(a))

while True:
    try:
        print(next(a))
    except:
        break


# In[14]:


import itertools

class CrazyIterator:
    # iterate over all bit patterns
    def __init__(self, bit_length: int) -> None:
        self.bit_length = bit_length

        # masks starting with 0
        self.masks = range(2 ** (bit_length - 1))
        self.digits = itertools.product(range(10), repeat=2)
        self.iterator = itertools.product(self.masks, self.digits)
        self.values = set()
        for mask, digits in self.iterator:
            bin_mask = bin(mask)[2:]
            bit_mask = (self.bit_length - len(bin_mask)) * "0" + bin_mask 
            # now we need to convert this madness to int
            res = bit_mask.replace("0", str(digits[0])).replace("1", str(digits[1]))
            self.values.add(res)

        self.vlist = sorted([int(i) for i in self.values])



# usage:
c = CrazyIterator(1)
for value in c.vlist:
    print(value)


# In[19]:


from typing import Generator, Iterator
import itertools # we will do some freaky shit, so stay tuned
import math

def sum_duodigit_smallest_multiple(n: int, crazy_iterator_size: int = 15):
    # first, we'll let all the duo digits be defined first. There's a good chunk of them, so that's that.
    d = [i if is_duodigit(i) else -1 for i in range(n + 1)]
    a = d.count(-1)
    print(a)
    # masks
    for mask in sorted(range(2 ** (crazy_iterator_size - 1)), key = lambda x: (bin(x).count('1'), x)):
        bin_mask = bin(mask)[2:]
        # bit_mask = "0" * (crazy_iterator_size - len(bin_mask)) + bin_mask
        for digits in itertools.product(range(10), repeat=2):
            value = int(bin_mask.replace("0", str(digits[0])).replace("1", str(digits[1])))
            for z in range(1, min(math.isqrt(value) + 1, len(d))):
                if d[z] == -1 and value % z == 0:
                    print(z, value)
                    d[z] = value
                    if value // z < len(d) and d[value // z] == -1: d[value // z] = value
    for i in enumerate(d):
        print(i)
    return sum(d)

sum_duodigit_smallest_multiple(150)










# In[ ]:




