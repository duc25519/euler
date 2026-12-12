#!/usr/bin/env python
# coding: utf-8

# In[1]:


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


# In[2]:


def continued_fraction(l: list[int]) -> Fraction:
    t = Fraction(0)
    for i in range(len(l) - 1, 0, -1):
        t = t + Fraction(l[i])
        t = t.inv()
    return t + Fraction(l[0])


def sqrt2_cont(n: int) -> list[int]:
    return [1] + [2 for _ in range(n)] 

continued_fraction(sqrt2_cont(4)).n


# In[4]:


z = 0
for i in range(1, 1001):
    f = continued_fraction(sqrt2_cont(i))
    x, y = f.n, f.d
    if len(str(x)) > len(str(y)): z += 1
print(z)


# In[ ]:




