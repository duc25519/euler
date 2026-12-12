#!/usr/bin/env python
# coding: utf-8

# Use the formula number of subrectangles $$M(m, n) = \frac{mn(m + 1)(n + 1)}{4}$$

# In[8]:


t = 10 ** 17
v = 2 * 10 ** 6
d = 0
x = 0
y = 0
for i in range(1, 1000):
    for j in range(1, 1000):
        a = i * j * (i + 1) * (j + 1) // 4
        if abs(v - a) < t: 
            t = abs(v - a)
            d = 1 if a > v else -1
            x = i
            y = j 
print(t, d, x, y)


# In[10]:


print(x * y)


# In[ ]:




