#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Basically since I'm smartass this problem was solved by hand lmao. The fractions are: $$\frac{16}{64}, \frac{19}{95},  \frac{49}{98} ,\frac{26}{65}$$

# In[2]:


for i in range(10, 100):
    for j in range(i + 1, 100):
        if i != j and math.gcd(i, j) > 1 and (i % 10 == j // 10):
            a = i // 10
            b = j % 10
            if i * b == j * a:
                print(i, j)


# I lied wtf do you expect

# now we just need to reduce that

# In[3]:


a = 16 * 19 * 26 * 49
b = 64 * 95 * 65 * 98
# reduce 
k = math.gcd(a, b)
print(b // k)


# In[ ]:




