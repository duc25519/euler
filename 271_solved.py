#!/usr/bin/env python
# coding: utf-8

# In[8]:


from sympy.ntheory.residue_ntheory import nthroot_mod
l = nthroot_mod(1, 3, 91, all_roots = True)
print(l, sum(l))


# what the fuck
# 
# sympy is terrifying

# In[9]:


N = 13082761331670030
l = nthroot_mod(1, 3, N, all_roots = True)
print(sum(l) - 1)


# In[ ]:




