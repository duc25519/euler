#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math, os, sys, itertools, decimal
import numpy as np
import pandas as pd


# For this problem, we just create the interpolating polynomial for a sequence, and go up to find the point which it is wrong. So use the function in `np` (or not)

# In[ ]:


def vandermonde_matrix(n: int) -> np.ndarray:

    l = []
    for i in range(1, n + 1):
        z = []
        for j in range(n):
            z.append(i ** j)
        l.append(z)
    return l



def interpolate(l: list[int]) -> list[int]:
    n = len(l)
    y = np.array(l)
    v_matrix = np.array(vandermonde_matrix(n))
    result = np.linalg.solve(v_matrix, y)

    # smoothening?
    z = []
    for i in result:
        q = int(np.rint(i))
        print(i, np.isclose(np.float64(q), np.float64(i)))
        z.append(int(q) if np.isclose(np.float64(q), np.float64(i)) else np.float64(i))
    print()
    return z



def polynomial_evaluate(p: list[np.float64], x: np.float64) -> np.float64 | int:
    t = 1.0
    z = 0.0
    for i in p:
        z += i * t
        t *= x
    q = np.round(z)

    return int(q) if np.isclose(np.float64(q), np.float64(z)) else np.float64(z)



l = [1, 8]

v = list(interpolate(l))
print(f"Interpolated: {v}")
for i in range(1, len(l) + 1):

    print(f"Interpolate at x = {i}: {polynomial_evaluate(v, i)}")


# In[3]:


def u(n: int) -> int:
    return n ** 3


deg = 3


t = 0
interpolations = []

for i in range(1, deg + 1):
    U = [u(j) for j in range(1, i + 1)]
    print(U, f"length {i} => identifying polynomial of degree {i - 1}")

    z = interpolate(U)
    interpolations.append(z)
    print("Interpolation:", z)
    # for j in range(1, i + 1):
    #     print(f"Interpolate test at {j}: {polynomial_evaluate(z, j)}")
    print("\n---FIT test---")
    j = 1
    while True:
        v = polynomial_evaluate(z, j)
        print(f"Interpolation test at {j}: {v}")
        print(f"Actual value: {u(j)}")
        if v != u(j):
            print(f"\n--FIT detected!-- \nValue = {v}")
            t += v
            print(f"\n---\nSum of FIT: {t}\n---\n")
            break
        else:
            print(f"--PASSED!--\n")
        j += 1
    print("\n\n")

print(f"\n\n-FIT SUM: {t}\n\n")
for i in interpolations:
    print(i)


# In[ ]:


def u(n: int) -> int:
    return sum((-1)**k * n**k for k in range(11))

deg = 10


t = 0
interpolations = []

for i in range(1, deg + 1):
    U = [u(j) for j in range(1, i + 1)]
    print(U, f"length {i} => identifying polynomial of degree {i - 1}")

    z = interpolate(U)
    interpolations.append(z)
    print("Interpolation:", z)
    # for j in range(1, i + 1):
    #     print(f"Interpolate test at {j}: {polynomial_evaluate(z, j)}")
    print("\n---FIT test---")
    j = 1
    while True:
        v = polynomial_evaluate(z, j)
        print(f"Interpolation test at {j}: {v}")
        print(f"Actual value: {u(j)}")
        if v != u(j):
            print(f"\n--FIT detected!-- \nValue = {v}")
            t += v
            print(f"\n---\nSum of FIT: {t}\n---\n")
            break
        else:
            print(f"--PASSED!--\n")
        j += 1
    print("\n\n")


print(f"\n\n-FIT SUM: {t}\n\n")
for i in interpolations:
    print(i)


# In[5]:


for i in range(1, 10):
    if math.gcd(i, 9) == 1:
        t = 1
        z = i
        while z % 9 != 1:
            t += 1
            z = (z * i) % 9
        print(i, t, z)


# In[ ]:




