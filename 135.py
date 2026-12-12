#!/usr/bin/env python
# coding: utf-8

# Let the three terms of an AP be $a, \frac{a + b}{2}, b$. We have:
# 
# $$
# n = b^2 - \left(\frac{a + b}{2}\right)^2 - a^2 \\~\\
# 
# = b^2 - a^2 - \frac{(a + b)^2}{4} \\~\\
# = (b - a)(b + a) - \frac{(b + a)^2}{4} \\~\\
# = (b + a) \left( b - a - \frac{b + a}{4} \right) \\~\\
# \implies 4n = (b + a)(4b - 4a - (b + a)) = (b + a)(3b - 5a)
# $$
# 

# We test the case $n = 27$:
# 

# In[2]:


a = 20
b = 34
assert 4 * 27 == (b + a) * (3 * b - 5 * a)

a = 6
b = 12
assert 4 * 27 == (b + a) * (3 * b - 5 * a)


# Furthermore, we note that $b + a$ and $3b - 5a$ are either both even or both odd, as the subtraction $(3b - 5a) - (b + a) = 2b - 6a$ is always divisible by $2$. Since their product is an even number, they must be both even.
# 
# Since their product is $4n$, they must also be both $\geq 4n$. We have $b + a \leq 4n \implies b \leq 4n - a$ and $3b - 5a \leq 4n \implies b \leq \frac{4n + 5a}{3}$. There's also $a < b < a + b < 4n$.

# In[18]:


from __future__ import annotations
from cmath import isclose
import math

def solve(x: int, y: int) -> tuple[float, float]:
    # solves a + b = x and 3a - 5b = y
    v = 3 * x - y
    # if v % 8 != 0:
    #     return (-1, -1)
    b = v / 8
    a = x - b 
    return (a, b)

def isint(a: float) -> bool:
    return math.isclose(a, int(a))

def solutions(n: int) -> list[tuple[int, int]]:
    results = []
    n *= 4
    v = math.ceil(math.sqrt(n)) + 4 # bound for divisor check

    for d in range(1, v):
        if n % d == 0:
            b1, a1 = solve(d, n // d)
            # check conditions:
            if isint(b1) and isint(a1): 
                b1, a1 = int(b1), int(a1)
                if b1 > a1> 0 and 3 * b1 > 5 * a1 and b1 <= (4 * n + 5 * a1) / 3:
                    results.append((a1, b1))

            b1, a1 = solve(n // d, d)
                        # check conditions:
            if isint(b1) and isint(a1): 
                b1, a1 = int(b1), int(a1)
                if b1 > a1 > 0 and 3 * b1 > 5 * a1 and b1 <= (4 * n + 5 * a1) / 3:
                    results.append((a1, b1))

    return list(set(results))

solutions(27)



# In[22]:


for i in solutions(1155):
    x, y, z = i[1], (i[1] + i[0]) // 2, i[0]
    print(x * x - y * y - z * z)


# In[23]:


t = 0
for i in range(1, 10 ** 6):
    if len(solutions(i)) == 10:
        print(i)
        t += 1
t



# In[ ]:




