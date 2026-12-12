#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[2]:


def small_miller_rabin(n: int) -> bool:
    p = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for i in p:
        if n == i:
            return True
        elif n % i == 0:
            return False
        a = i
        x = pow(a, d, n)
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1 and x != 1 and x != n - 1:
                return False
            x = y
        if y != 1:
            return False
    return True


small_miller_rabin(10 ** 9 + 7)


# In[3]:


def is_square(n: int) -> int:
    a = math.isqrt(n)
    return a if a * a == n else -1

is_square(961)


# In[4]:


i = 1
t = 50
while t > 0:
    i += 1
    if small_miller_rabin(i):
        s = str(i * i)
        if s != s[::-1]:
            a = is_square(int(s[::-1]))
            if small_miller_rabin(a):
                print(i, a)
                t -= 1



# In[13]:


s = """13 31
31 13
113 311
311 113
1021 1201
1031 1301
1103 3011
1201 1021
1301 1031
3011 1103
11003 30011
30011 11003
110221 122011
111211 112111
112111 111211
122011 110221
1000211 1120001
1001003 3001001
1010201 1020101
1020101 1010201
1100311 1130011
1101103 3011011
1101211 1121011
1102111 1112011
1111021 1201111
1112011 1102111
1120001 1000211
1121011 1101211
1130011 1100311
1201111 1111021
3001001 1001003
3011011 1101103
10002121 12120001
10011101 10111001
10012001 10021001
10020121 12102001
10021001 10012001
10100113 31100101
10100201 10200101
10111001 10011101
10200101 10100201
11000113 31100011
11012011 11021011
11021011 11012011
11100121 12100111
12100111 11100121
12102001 10020121
12120001 10002121
31100011 11000113
31100101 10100113"""

v = set()
for line in s.split("\n"):
    a, b = map(int, line.strip("\n").split())
    v.add(a * a)
    v.add(b * b)
l = list(sorted(v))
print(l)    


# In[14]:


sum(l[:50])


# In[ ]:




