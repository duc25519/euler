#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[12]:


class Fraction:
    def __init__(self, a: int, b: int = 1) -> None:
        k = math.gcd(a, b)
        self.n = a // k
        self.d = b // k

    def __float__(self) -> float:
        return self.n / self.d

    def __str__(self) -> str:
        return f"{self.n} / {self.d}"

    def __add__(self, other: "Fraction | int") -> "Fraction":
        if isinstance(other, int):
            other = Fraction(other, 1)
        return Fraction(self.n * other.d + self.d * other.n, self.d * other.d)

    def __sub__(self, other: "Fraction | int") -> "Fraction":
        if isinstance(other, int):
            other = Fraction(other, 1)
        return Fraction(self.n * other.d - self.d * other.n, self.d * other.d)

    def __mul__(self, other: "Fraction | int") -> "Fraction":
        if isinstance(other, int):
            other = Fraction(other, 1)
        return Fraction(self.n * other.n, self.d * other.d)

    def __truediv__(self, other: "Fraction | int") -> "Fraction":
        if isinstance(other, int):
            other = Fraction(other, 1)
        return Fraction(self.n * other.d, self.d * other.n)

    def inv(self) -> "Fraction":
        return Fraction(self.d, self.n)


# In[17]:


print(Fraction(3, 4) / Fraction(1, 2))


# In[8]:


(1.0).as_integer_ratio()


# In[13]:


def fraction_approximate(f: float) -> Fraction:
    z = f.as_integer_ratio()
    return Fraction(z[0], z[1])

print(fraction_approximate(math.sqrt(2)))


# In[7]:


math.sqrt(2)


# In[30]:


def approximate_square_root(n: int) -> Fraction:
    b = Fraction(1)
    for _ in range(12):
        b = (b + Fraction(n) / b) / Fraction(2)
        # print(len(str(b.n)))
    return b

print(approximate_square_root(3))


# In[31]:


def approximate_fraction(f: Fraction, z: int) -> str:
    s = ""
    v = f.n // f.d
    s += f"{v}."

    a = f.n % f.d
    for _ in range(z):
        a *= 10
        s += str(a // f.d)
        a %= f.d
    return s

approximate_fraction(Fraction(13,10), 3)


# In[36]:


s = approximate_fraction(approximate_square_root(2), 100)
print(s)
print(s[s.index(".") + 1:])
z = s[s.index(".") + 1:]
t = 0
for i in z: t += int(i)
t


# In[37]:


s = approximate_fraction(approximate_square_root(13), 1000)
z = s[s.index(".") + 1:]
print(z)

print(sum(int(i) for i in z))


# In[ ]:




