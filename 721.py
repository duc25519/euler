#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import mpmath as mp
import numpy as np


# In[2]:


np.sqrt(10 ** 18)


# In[3]:


type(mp.sin(1))


# In[4]:


mp.mpf("2")


# In[5]:


class Radical:
    def __init__(self, a: int, b: int, c: int) -> None:
        self.a = a
        self.b = b
        self.c = c

    def value(self) -> mp.ctx_mp_python.mpf:
        return self.a + mp.sqrt(self.c) * self.b 

    def __add__(self, other: "Radical") -> "Radical":
        return Radical(
            self.a + other.a, 
            self.b + other.b,
            self.c
        )

    def __sub__(self, other: "Radical") -> "Radical":
        return Radical(
            self.a - other.a, 
            self.b - other.b,
            self.c
        )

    def __mul__(self, other: "Radical") -> "Radical":
        assert self.c == other.c
        return Radical(
            self.a * other.a + self.b * other.b * other.c,
            self.a * other.b + other.a * self.b,
            self.c
        )

    def __int__(self) -> int:
        return int(self.value())

    def __str__(self) -> str:
        return f"{self.a} + {self.b} sqrt({self.c})"


# In[6]:


int(mp.mpf("23"))


# In[7]:


# we need a better ceil_sqrt
def ceil_sqrt(n: int) -> int:
    a = math.isqrt(n)
    return a if a * a == n else a + 1

ceil_sqrt(5)


# In[8]:


def radical_pow(r: Radical, n: int) -> Radical:
    c = r.c
    t: Radical = Radical(1, 0, c)
    while n > 0:
        if n % 2 == 1: t = t * r
        r *= r
        n //= 2
    return t

def f(a: int, n: int) -> int:
    return int(radical_pow(
        Radical(ceil_sqrt(a), 1, a), n
    ))

f(5, 10) 


# In[9]:


a = 5
b = 12
z = radical_pow(
    Radical(ceil_sqrt(a), 1, a), b
)
print(z)
print(int(z))


# In[ ]:





# In[ ]:


def G(x: int) -> int:
    t = 0
    for i in range(1, x + 1):
        t += f(i, i * i)
    return t % 999999937

G(1000)


# In[ ]:




