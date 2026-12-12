#!/usr/bin/env python
# coding: utf-8

# In[8]:


import math
import sys

sys.set_int_max_str_digits(100000)

def is_pandigital(s: str) -> bool:
    return len(s) == 9 and "".join(sorted(s)) == "123456789"

is_pandigital("qqqaushf iawejf hawr321654987"[-9:])


# In[9]:


a, b = 0, 1
i = 1
while True:
    i += 1
    a, b = b, a + b
    s = str(b)
    if is_pandigital(s[:9]) and is_pandigital(s[-9:]):
        print(s)
        print(i)
        break



# In[ ]:




