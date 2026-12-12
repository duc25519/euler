#!/usr/bin/env python
# coding: utf-8

# Define $[a(n)]_{i=1}^\infty$ be the sequence that starts with an integer $n$ and increments by $m$. In other words:
# 
# $$
# \begin{cases}
# a(n)_0 = n \\ 
# a(n)_{i} = a(n)_{i - 1} + i + n
# \end{cases}
# $$
# 
# First, we'll verify the sequence with some Python:

# In[2]:


def a(n: int, m: int) -> int:
    return n if m == 0  else a(n, m - 1) + m + n

for i in range(15):
    print(a(10, i))


# Our problem is now to find $a(n)_m$ such that $(n + m) \mid a(n)_m$. We first will evaluate $a(n)_m$. 
# 
# $$
# a(n)_0 = n \\
# a(n)_1 = n + n + 1 \\
# a(n)_2 = a(n)_1 + n + 2 = n + n + 1 + n + 2 = 3n + 3 \\
# a(n)_3 = a(n)_2 + n + 3 = 3n + 3 + n + 3 = 4n + 6 \\
# a(n)_4 = a(n)_3 + n + 4 = 4n + 6 + n + 4 = 5n + 10 \\
# $$
# 
# In fact, we can prove that if $m > 0$:
# 
# $$
# a(n)_m = \sum_{i=n}^{n+m} i 
# $$
# 
# We can prove this with induction, so of course I skip
# 
# Recall the triangle number $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$, we have:
# 
# $$
# a(n)_m = \left(\sum_{i=1}^{n+m} i\right) - \left(\sum_{i=1}^{n-1} i\right) = \frac{(n + m)(n + m + 1)}{2} - \frac{(n - 1)n}{2} \\ 
# = \frac{(n + m)^2 + n + m -(n^2 - n)}{2} \\
# = \frac{n^2 + 2mn + m^2 + m + n -n^2 + n}{2} \\ 
# = \frac{m^2 + 2mn + 2n + m}{2} = \frac{m(m + 2n) + m + 2n}{2} = \frac{(m + 1)(m + 2n)}{2}
# $$
# 
# Also note that the fraction $\frac{(m + 1)(m + 2n)}{2}$ is always an integer, since the product $(m + 1)(m + 2n)$ is always divisble by $2$ because at least one term is guaranteed to be even.
# 
# and we'll test this....

# In[4]:


def a_fast(n: int, m: int) -> int:
    return (m + 1) * (m + 2*n) // 2

for i in range(15):
    print(a_fast(10, i))


# seems legit....

# Now, we need to find values of $m$ such that $\frac{(m + 1)(m + 2n)}{2}$ is divisble by $m + n$. Well, we'll start simple...

# In[9]:


def S_below(n: int, limit: int = 101) -> dict[int, int]:
    d = {}
    for i in range(1, limit):
        if ((i + 1) * (i + 2*n) // 2) % (i + n) == 0:
            d[i] = ((i + 1) * (i + 2*n) // 2) // (i + n) - i
    return d

d = S_below(100, 1001)
for i in d:
    print(i, d[i])


# Let $\frac{(m + 1)(m + 2n)}{2} = k(m + n)$  for some $a$. Since LHS is a quadratic expression of $m$, and RHS is a linear expression of $m$, we have $k$ is a linear expression on $m$. Let $k = m + b$.
# 
# $$
# \frac{(m + 1)(m + 2n)}{2} = (m + b)(m + n) \\~\\
# \iff \frac{m^2 + (2n + 1)m + 2n}{2} = m^2 + (n + b)m + bn \\~\\
# \iff m^2 + (2n + 1)m + 2n = 2m^2 + 2(n + b)m + 2an \\~\\
# \iff m^2 + (2n + 2b - 2n - 1)m + (2b - 2)n = 0 (\text{   here we take RHS - LHS})\\~\\ 
# \iff m^2 + (2b - 1)m + (2b - 2)n = 0 
# $$
# 
# We're once again search for those $b$...

# In[19]:


def b_below(n: int, limit: int = 101) -> dict[int, int]:
    d = {}
    for i in range(1, limit):
        if ((i + 1) * (i + 2*n) // 2) % (i + n) == 0:
            d[i] = ((i + 1) * (i + 2*n) // 2) // (i + n) - i
    return d

d = S_below(10)
for i in d:
    print(i, d[i])


# ok, this is kind of getting nowhere. What if it's $(n + m) \mid (m + 1)(m + 2n)$ instead?

# In[16]:


def S_below_other(n: int, limit: int = 101) -> dict[int, int]:
    d = {}
    for i in range(1, limit):
        if ((i + 1) * (i + 2*n)) % (i + n) == 0:
            d[i] = ((i + 1) * (i + 2*n)) // (i + n) - i
    return d

def b_below_other(n: int, limit: int = 101) -> dict[int, int]:
    d = {}
    for i in range(1, limit):
        if ((i + 1) * (i + 2*n)) % (i + n) == 0:
            d[i] = ((i + 1) * (i + 2*n)) // (i + n) - i
    return d

d = b_below_other(10)
for i in d:
    print(i, d[i])


# $$
# (m + 1)(m + 2n) = 2k(m + n) = 2km + 2kn = m^2 + (2n + 1)m + 2n \\
# \implies m^2 + (2n + 1 - 2k)m + 2n(1 - 2k) = 0 \\
# \implies \begin{cases}
# m = 2k - 1 \\
# m = -2n & \text{invalid because } m > 0
# \end{cases}
# $$
# 
# I can't even solve a goddamn quadratic what the fuck

# In[27]:


# so now we define the values of $k$:

def k_search(n: int, limit: int = 101) -> list[tuple[int, int]]:
    res: list[tuple[int, int]] = []
    for m in range(1, limit):
        if (m + 1) * (m + 2 * n) % (m + n) == 0:
            z = (m + 1) * (m + 2 * n) // (m + n)
            if z % 2 == 0:
                k = z // 2
                print(f"m, n = {m}, {n}")
                print(f"m + 1 = {m + 1}")
                print(f"m + 2n = {m + 2 * n}")
                print(f"2k = {2 * k}")
                print(f"m + n = {m + n}")
                print(f"{m + 1} * {(m + 2 * n)} = {2*k} * {m + n}")
                print()
                res.append((k, m))
    return res

k_search(10)


# In[ ]:




