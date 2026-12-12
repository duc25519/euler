#!/usr/bin/env python
# coding: utf-8

# In[23]:


N = 2 * 10 ** 6

l = [0 for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(2 * i, N + 1, i):
        l[j] += i
l[284]


# In[26]:


z = [0 for _ in range(N + 1)]

t = 0
for i in range(2, 10 ** 6 + 1):
    if z[i] == 0:
        a = i
        s = set()
        while True:
            s.add(a)
            a = l[a]
            if a > 10 ** 6: 
                print(i, s)
                for j in s:
                    # print(j)
                    if z[j] == 0: z[j] = -1
                break
            elif a in s:
                print(i, s)
                g = min(s)
                for j in s:
                    if z[j] == 0: z[j] = g
                break
z[15472]


# In[27]:


from collections import Counter
Counter(z[:10 ** 6])


# In[ ]:




