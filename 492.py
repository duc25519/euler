#!/usr/bin/env python
# coding: utf-8

# Let $a = 6, b = 10$. Then we have:
# 
# $$
# a_1 = 1 \\~\\
# a_n = a \times {a_n}^2 + b a_n + \frac{b^2 - 2b - 8}{4a}
# $$
# 
# Using [Iterated functions](https://en.wikipedia.org/wiki/Iterated_function#Examples) we have:
# 
# $$
# a_n = \frac{2\alpha^{2^n} + 2\alpha^{-2^n} - b}{2a} = \frac{2(\alpha^{2^n} + \frac{1}{\alpha^{2^n}})}{2a}
# $$
# 
# Where $\displaystyle{\alpha = \frac{2ax + b \pm \sqrt{(2ax + b)^2 - 16}}{4}}$

# In[1]:


import math
a = 6
b = 10
x = 1
z = 2*a*x + b

alpha = [
	(z + math.sqrt(z ** 2 - 16)) / 4,
	(z - math.sqrt(z ** 2 - 16)) / 4,
]

alpha


# Hwy, Đức from the past! Đức from the present comes with a crazy idea: what if we just take EVERYTHING MODULO THAT PRIME?

# In[5]:


def is_quadratic_residue(a: int, p: int) -> bool:
    assert p % 2 == 1
    return pow(a, (p - 1) // 2, p) == 1

def is_quadratic_nonresidue(a: int, p: int) -> bool:
    return not is_quadratic_residue(a, p)

def find_quadratic_residue(p: int) -> int:
    for i in range(2, p):
        if is_quadratic_residue(i, p):
            return i
    return -1

def find_quadratic_nonresidue(p: int) -> int:
    for i in range(2, p):
        if not is_quadratic_residue(i, p):
            return i
    return -1

is_quadratic_residue(13, 17)


# In[6]:


import secrets
def special_pow_mod(a: int, b: int, p: int) -> int:
    # evaluates a^2^b % p
    if b == 0: return a % p
    else:
        c = a
        for _ in range(b):
            c = (c * c) % p
        return c % p

# test
p1 = 10 ** 9 + 7
p2 = 998244353
for _ in range(100):
    a = secrets.randbelow(1001)
    b = secrets.randbelow(20)

    assert special_pow_mod(a, b, p1) == pow(a, 2 ** b, p1) and special_pow_mod(a, b, p2) == pow(a, 2 ** b, p2)


# In[17]:


def tonellli_shanks(n: int, p: int) -> int:
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = find_quadratic_nonresidue(p)
    assert z != -1
    m = s
    c = pow(z, q, p)
    t = pow(n, q, p)
    r = pow(n, (q + 1) // 2, p)
    while True:
        if t == 0:
            return 0
        elif t == 1:
            return r
        i = 0
        a = t
        while True:
            i += 1
            a = a * a % p
            if i == m: return -1 
            if a == 1: break

        b = special_pow_mod(c, m - i - 1, p)
        m = i
        c = (b * b) % p
        t = (t * b * b) % p 
        r = (r * b) % p

z = tonellli_shanks(13, 17)    
z ** 2 % 17



# In[18]:


def test_tonelli_shanks():
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 97]:
        for n in range(p):
            print(f"Testing with {n, p}")
            r = tonellli_shanks(n, p)

            if r == -1:
                # Verify that n really has no square root.
                assert all(x * x % p != n for x in range(p))
            else:
                assert 0 <= r < p
                assert r * r % p == n

test_tonelli_shanks()


# 

# There are 2 alphas, but the sum $\alpha^{2^n} + \alpha^{-2^n}$ should be the same...

# In[2]:


n = 1
[math.pow(i, 2 ** n) + math.pow(i, -2 ** n) for i in alpha]


# dangerously close to $119$...

# We construct an alternative sequence: 
# $$
# a_n = \frac{2\alpha^{2^n} + 2\alpha^{-2^n} - b}{2a} \\~\\
# = \frac{2 \left(\alpha^{2^n} + \frac{1}{\alpha^{2^n}}\right) - b}{2a}
# $$
# 
# Let $v_n = \alpha^{2^n} + \frac{1}{\alpha^{2^n}}$, then:
# 
# $$
# \begin{cases}
# v_0 = 11 &\text{why not} \\
# v_1 = 119 &\text{ as we found above} \\
# v_{n + 1} = {v_n}^2 - 2 \\
# \end{cases}
# $$
# 

# Let $x = 1$. We define $f(x) = a \times {a_n}^2 + b a_n + \frac{b^2 - 2b - 8}{4a}$ with $a = 6, b = 10$. Then 

# $$
# a_1 = x \\~\\
# a_2 = f(x) = \frac{2v_1 - b}{2a}\\~\\
# a_n = f^{[n-1]}(x) = \frac{2v_{n-1} - b}{2a}
# $$
# 
# where $f^{[n-1]}(x) = \underbrace{f(f(\dots f(x)))}_{n-1}$

# In[3]:


a_1 = 1
a_2 = 6 * a_1 * a_1 + 10 * a_1 + 3


v_0 =11
v_1 = 119
v_2 = v_1 * v_1 - 1

(2 * v_0 - b) / (2*a)


# if we set $a = 1, b = 0$, then:
# 
# $$
# v_n = 
# \begin{cases} 
# 11 & n = 0 \\
# {v_n}^2 + b v_n + \frac{b^2 - 2b - 8}{4a} & n \geq 1
# \end{cases}
# $$

# In[4]:


v = [11]
for i in range(5):
    v.append(v[-1] * v[-1] - 2)

for i in v:
    print(i)


# In[5]:


a_v = 1
b_v = 0
x_v = 11

z_v = 2 * a_v * x_v + b_v

alpha_v = [
	(z_v + math.sqrt(z_v ** 2 - 16)) / 4,
	(z_v - math.sqrt(z_v ** 2 - 16)) / 4,
]

alpha_v


# In[10]:


n = 8
[int(math.pow(i, 2 ** n) + math.pow(i, -2 ** n)) for i in alpha_v]


# In[ ]:




