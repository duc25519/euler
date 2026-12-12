#!/usr/bin/env python
# coding: utf-8

# In[1]:


from sympy import sieve
from bisect import bisect_left
from itertools import accumulate


def check_bisect_in(l: list[int], a: int) -> int: 
    # returns the index if in list, if not return -1
    z = bisect_left(l, a)
    if z >= len(l): 
        return -1
    return z if l[z] == a else -1

assert check_bisect_in([1, 2, 3, 4], 3) != -1
assert check_bisect_in([1, 2, 3, 6], 4) == -1



# In[ ]:


sieve.extend(10 ** 2)
primes = list(sieve._list)
prefixes = [0] + list(accumulate(primes))

s = 0
r = 0

for prime in primes:
    for idx, val in enumerate(prefixes):
        z = check_bisect_in(prefixes, prime + val)
        if z != -1:
            if idx == 0 and z > r:
                r = z
                s = prime
            elif idx > 0 and z - (idx - 1) > r:
                r = z - (idx - 1)
                s = prime
            print(r, s)





# In[ ]:




