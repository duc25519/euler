#!/usr/bin/env python
# coding: utf-8

# The first value of row $n$ is $1 + \frac{(n - 1)n}{2}$. How do I know? I just guessed it lol.
# 
# We can also get all the values of the $n$'th row simply by noting that it has $n$ values. 

# In[2]:


def get_row(n: int) -> list[int]:
    first = 1 + n * (n - 1) // 2
    return list(range(first, first + n))

def rows(n: int) -> list[list[int]]:
    return [get_row(n - 1), get_row(n), get_row(n + 1)]

rows(3)


# In[ ]:


from sympy.ntheory import isprime

dx = [-1, 0, 1, -1, 1, -1, 0, 1]
dy = [-1, -1, -1, 0, 0, 1, 1, 1]

def S(n: int) -> int:
    t = 0
    l = rows(n)
    b = [[bool(isprime(j)) for j in i] for i in l]
    r = []

    for i in b:
        q = len(i)
        r.append([False for _ in range(q)])

    for i in range(len(b)):
        for j in range(len(b[i])):
            positions: list[tuple[int, int]] = []
            if b[i][j]:
                for p, q in zip(dx, dy):
                    x, y = i + p, j + q
                    if 0 <= x < len(b) and 0 <= y < len(b[x]) and b[x][y]: 
                        positions.append((x, y))
            if len(positions) >= 2:
                r[i][j] = True
                for (x, y) in positions:
                    r[x][y] = True

    for (i, v) in zip(l[1], r[1]):
        if v:
            print(i)
            t += i
    return t

S(8)






# In[28]:


S(10000)


# In[ ]:




