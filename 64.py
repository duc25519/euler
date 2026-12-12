#!/usr/bin/env python
# coding: utf-8

# Algorithm to compute square root: https://en.wikipedia.org/wiki/Integer_square_root#Continued_fraction_of_%E2%88%9Ac_based_on_isqrt

# In[1]:


from math import isqrt

def sqrt_cont_frac(n: int) -> tuple[int, list[int]]:
    a0 = isqrt(n)
    if a0 * a0 == n: return (a0, [])

    m, d, a = 0, 1, a0
    p = []
    s = set()
    while True:
        m_next = d * a - m
        d_next = (n - m_next * m_next) // d
        a_next = (a0 + m_next) // d_next

        if (m_next, d_next, a_next) in s:
            break
        s.add((m_next, d_next, a_next))
        p.append(a_next)
        m, d, a = m_next, d_next, a_next
    return (a0, p)

sqrt_cont_frac(23)


# In[3]:


t = 0
for i in range(2, 10001):
    v = sqrt_cont_frac(i)
    if len(v[1]) % 2 == 1:
        t += 1
t


# In[ ]:




