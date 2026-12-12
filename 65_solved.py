#!/usr/bin/env python
# coding: utf-8

# Python's fraction module sucks, let's write our own

# In[7]:


import math

class Fraction:
    def __init__(self, a: int, b: int | None = None) -> None:
        assert b != 0, "Error: Fraction Denominator Can Not Be Zero"
        if b is None:
            b = 1
        elif b < 0:
            a = -a
            b = -b
        k= math.gcd(abs(a), abs(b))
        self.n = a // k
        self.d = b // k

    def __add__(self, other: "Fraction"):
        return Fraction(self.n * other.d + self.d * other.n, self.d * other.d)

    def __sub__(self) -> "Fraction":
        return Fraction(-self.n, -self.d)

    def __sub__(self, other: "Fraction") -> "Fraction":
        return Fraction(self.n * other.d - self.d * other.n, self.d * other.d)

    def __mul__(self, other: "Fraction") -> "Fraction":
        return Fraction(self.n * other.n, self.d * other.d)

    def __div__(self, other: "Fraction") -> "Fraction":
        return Fraction(self.n * other.d, self.d * other.n)

    def inv(self) -> Fraction:
        return Fraction(self.d, self.n)

    def __str__(self) -> str:
        return f"{self.n} / {self.d}"

f = Fraction(2, 3) + Fraction(2)
print(f)


# In[10]:


def continued_fraction(l: list[int]) -> Fraction:
    z = l[1:]
    t = Fraction(0)
    for i in range(len(l) - 1, 0, -1):
        t = t + Fraction(l[i])
        t = t.inv()
    return t + Fraction(l[0])

print(continued_fraction([2, 1, 2, 1, 1]))


# In[11]:


def cont_frac_e(n: int) -> list[int]:
    l = [2, 1]
    i = 2
    while len(l) < n:
        l.append(i)
        l.append(1)
        l.append(1)
        i += 2
    return l[:n]

cont_frac_e(10)


# The example considers the sum to be $1 + 4 + 5 + 7$, so is the number $1457$? Let's check...

# In[12]:


continued_fraction(cont_frac_e(10)).n


# Let's go!

# In[13]:


a = continued_fraction(cont_frac_e(100)).n
print(sum(int(i) for i in str(a)))


# In[ ]:




