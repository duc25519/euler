#!/usr/bin/env python
# coding: utf-8

# Let an almost-equilateral triangle exists with shape $(a, a - 1, a - 1)$ or  $(a, a + 1, a + 1)$. We note that the height $h$ of such a triangle would be $\sqrt{(a - 1)^2 - \left(\frac{a}{2}\right)^2}$ or $\sqrt{(a + 1)^2 - \left(\frac{a}{2}\right)^2}$. Since the area is an integer, we note that 

# In[5]:


from math import isqrt
def is_square(n: int) -> int:
    a = isqrt(n)
    return a if a * a == n else -1

t = 0
i = 2

while True:
    if 6 * i - 2 > 10 ** 9: 
        break
    if is_square((2 * i - 1) ** 2 - i ** 2) != -1:
        print("Found:", 2 * i, 2 * i - 1, 2 * i - 1)
        t += (6 * i - 2)
    if is_square((2 * i + 1) ** 2 - i ** 2) != -1:
        print("Found:", 2 * i, 2 * i + 1, 2 * i + 1)
        t += (6 * i + 2)
    i += 1
print(i)



# In[6]:


t


# In[ ]:




