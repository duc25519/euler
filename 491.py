#!/usr/bin/env python
# coding: utf-8

# In[22]:


import itertools

def div(s: list[str], n: int) -> bool:
    t = 0
    for i in s:
        assert len(i) == 1
        t = ((t * 10) + int(i)) % n
    return t % n == 0

div(list("123"), 3)



# In[23]:


l = []
for x, y in itertools.combinations(range(20), 2):
    s = ["0" for _ in range(20)]
    s[x] = '1'
    s[y] = '1'
    if div(s, 11):
        l.append((x, y))
len(l)


# In[24]:


l


# In[25]:


d = {i[0]: [] for i in l} 
for i in l:
    d[i[0]].append(i[1])
d


# In[26]:


q = list(Counter([i[0] for i in l]).values())
print(q)
print(len(q))


# In[ ]:




