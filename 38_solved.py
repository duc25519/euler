#!/usr/bin/env python
# coding: utf-8

# Algorithm: brute force up to $10^3$ or $10^4$.

# In[2]:


z = 0
for i in range(10 ** 4):
    s = ""
    j = 0
    while len(s) < 9:
        j += 1
        s += str(i * j)
    if len(s) == 9 and "".join(sorted(s)) == "123456789":
        print(i, j, s)
        z = max(z, int(s))
z



# In[1]:


from copy import deepcopy
deepcopy(3)


# In[ ]:




