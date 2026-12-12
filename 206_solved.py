#!/usr/bin/env python
# coding: utf-8

# In[6]:


h = "1_2_3_4_5_6_7_8_9_0"
print(len(h))
print([(i, h[i]) for i in range(len(h)) if h[i].isdigit()])


# We note that the square ends with $0$, which means it is the square of a number ending with $0$, therefore that number is divisible by $10$. The second last digit is also therefore $0$, (so the number ends with $00$)

# We identify the lower and upper bounds of the number

# In[13]:


import math
lb = int(h.replace("_", "0"))
rb = int(h.replace("_", "9"))
mb = math.isqrt(lb)
nb = math.isqrt(rb) + 1
print(mb, nb)


# In[16]:


for i in range(mb, nb + 1, 10):
    s = str(i * i)
    # formula: if j is even (0-index), then s[j] = j /2 + 1
    t = True
    # print(s)
    for j in range(0, len(s), 2):
        if int(s[j]) != ((j // 2) + 1) % 10:
            t = False
            break
    if t:
        print(s)
        break


# In[17]:


math.isqrt(int(s))


# In[ ]:




