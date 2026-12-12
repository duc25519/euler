#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math
import numpy as np


# In[2]:


class matrix_22:
    def __init__(self, a: int, b: int, c: int, d: int):
        # form
        # a b
        # c d
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def __str__(self):
        return f"\n{self.a} {self.b}\n{self.c} {self.d}\n"



"""
a b   e f 
c d x g h
"""


def matrix_22_add(A: matrix_22, B: matrix_22) -> matrix_22:
    a, b, c, d = A.a, A.b, A.c, A.d
    e, f, g, h = B.a, B.b, B.c, B.d
    return matrix_22(
        a + e, b + f, c + g, d + h
    )

def matrix_22_subtract(A: matrix_22, B: matrix_22) -> matrix_22:
    a, b, c, d = A.a, A.b, A.c, A.d
    e, f, g, h = B.a, B.b, B.c, B.d
    return matrix_22(
        a - e, b - f, c - g, d - h
    )

def matrix_22_multiply(A: matrix_22, B: matrix_22) -> matrix_22:
    a, b, c, d = A.a, A.b, A.c, A.d
    e, f, g, h = B.a, B.b, B.c, B.d
    return matrix_22(
		a*e + b*g,
		a*f + b*h,
		c*e + d*g,
		c*f + d*h
	)

def matrix_22_determinant(A: matrix_22) -> int:
    return A.a * A.d - A.b * A.c

def matrix_22_multiply_scalar(A: matrix_22, n: int) -> matrix_22:
    return matrix_22(
        A.a * n, A.b * n, A.c * n, A.d*n
    )

print(matrix_22_multiply(
	matrix_22(7, 5, 6, 3), matrix_22(2, 1, 5, 1)
))


# In[3]:


print(matrix_22_multiply_scalar(matrix_22(1, 2, 3, 4), 62))


# In[4]:


Fi = matrix_22(1, 1, 1, 0)
I = matrix_22(1, 0, 0, 1)


# In[5]:


def matrix_22_power(A: matrix_22, n: int) -> matrix_22:
    t = I
    while n > 0:
        if n % 2 == 1: t = matrix_22_multiply(t, A)
        A = matrix_22_multiply(A, A)
        n //= 2
    return t

print(matrix_22_power(Fi, 10))




# In[6]:


def fibonacci_number(n: int) -> int:
    return matrix_22_power(Fi, n).b

fibonacci_number(8)


# In[7]:


def matrix_22_mod(A: matrix_22, m: int) -> matrix_22:
    A.a = (A.a + m * 10) % m
    A.b = (A.b + m * 10) % m
    A.c = (A.c + m * 10) % m
    A.d = (A.d + m * 10) % m
    return A

def matrix_22_power_mod(A: matrix_22, n: int, m: int) -> matrix_22:
    t = I
    while n > 0:
        if n % 2 == 1:
            t = matrix_22_multiply(t, A)
            t = matrix_22_mod(t, m)

        A = matrix_22_multiply(A, A)
        A = matrix_22_mod(A, m)
        n //= 2
    return t

print(matrix_22_power_mod(Fi, 10 ** 15, 10 ** 6))


# In[12]:


print(matrix_22_subtract(matrix_22_multiply(Fi, Fi), matrix_22_multiply(Fi, I)))


# In[14]:


# inverse of B - I
np.linalg.inv(
    np.array([
        [0, 1], [1, -1]
    ])
)


# In[10]:


v = matrix_22_multiply(
	matrix_22(1, 1, 1, 0), 
	matrix_22(0, 1, 1, -1)
)
print(v)


# In[30]:


def F(n: int, x: int) -> int:
    B: matrix_22 = matrix_22_multiply_scalar(Fi, x)
    f = matrix_22_subtract(matrix_22_power(B, n + 1), I)
    print(f)

    x = B.a
    f = matrix_22_multiply(f, matrix_22(1, x, x, 1 - x))

    v =  x * x + x - 1
    f.a //= v
    f.b //= v
    f.c //= v
    f.d //= v
    print(f)
    return f.b

F(2, 129873)


# I will now bring this fucking shit to my grave: $$\frac{a}{b} \mod M = \frac{a \mod bM}{b}$$ if $b | a$

# turns out all this garbage doesn't matter and we have:
# 
# $$
# F_n(x) = \frac{f_{n + 1} x^{n + 1} + f_{n} x^{n + 2} - x}{x^2 + x - 1}
# $$

# In[40]:


def fibonacci_number_mod(n: int, m: int) -> int:
    return matrix_22_power_mod(Fi, n, m).b

fibonacci_number_mod(100, 20)


# In[41]:


M = math.factorial(15)
t = 0
n = 10 ** 15
for x in range(101):
    b = x * x + x - 1
    v = (fibonacci_number_mod(n + 1, b * M) * pow(x, n + 1, b * M)) % (b * M)
    v = (v + fibonacci_number_mod(n, b * M) * pow(x, n + 2, b * M)) % (b * M)
    v = (v - x) % (b * M)
    t += v // (b)
    t %= M
print(t)


# In[ ]:




