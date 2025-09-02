# %% [markdown]
# Formula to sum up a multiplicative function $g$: https://codeforces.com/blog/entry/117635
# 
# Assume we have multiplicative functions $f, g$. Define the partial sum
# 
# $$
# F(x) = \sum_{i=1}^x f(i), \ \ \ G(x) = \sum_{i=1}^x g(i)
# $$
# 
# So in this notebook, we try to identify $f, g, F, G$ and let
# 
# $$
# h(n) = \sum_{d | n} f(d)g\left(\frac{n}{d}\right) = \sum_{d | n} f\left(\frac{n}{d}\right)g(d)
# $$
# 
# or using Dirichlet convolution: $h = f * g$
# 
# And calculate the partial sum:
# 
# $$
# H(x) = \sum_{i=1}^x h(i)
# $$
# 
# We can do it via the formula 
# $$
# H(n) = \sum_{i=1}^{\left\lfloor\sqrt{n}\right\rfloor} f(i)G\left(\left\lfloor\frac{n}{i}\right\rfloor\right) + \sum_{j=1}^{\left\lfloor\sqrt{n}\right\rfloor} g(j)F\left(\left\lfloor \frac{n}{j} \right\rfloor \right) - F\left(\left\lfloor \sqrt{n}\right\rfloor \right)G\left(\left\lfloor \sqrt{n} \right\rfloor \right)

# %% [markdown]
# In problem 401:
# 
# $$
# f(x) = 1 \\
# g(x) = \text{Id}_2(x) = x^2 \\
# F(x) = \sum_{i=1}^x 1 = x \\
# G(x) = \sum_{i=1}^x x^2 = \frac{n(n+1)(2n+1)}{6} \\
# $$

# %%
import math

# %%
def f(x: int) -> int:
    return 1

def g(x: int) -> int:
    return x * x

def F(x: int) -> int:
    return x

def G(x: int) -> int:
    t = x * (x + 1) * (2*x + 1)
    return t // 6

# %%
def H(n: int) -> int:
    t = math.isqrt(n)
    x = 0
    y = 0
    z = 0
    for i in range(1, t + 1):
        x += f(i) * G(n // i)
        y += g(i) * F(n // i)
    return x + y - F(t) * G(t)

# for i in range(1, 7):
#     print(H(i))

# %%
mod = 10**9 + 7

def f_mod(x: int) -> int:
    return 1 % mod


def g_mod(x: int) -> int:
    global mod
    return (x * x) % mod


def F_mod(x: int) -> int:
    global mod
    return x % mod


def G_mod(x: int) -> int:
    global mod
    t = x * (x + 1) * (2*x + 1)
    return (t // 6) % mod

    # return t % mod * pow(6, -1, mod) % mod


def H_mod(n: int) -> int:
    t = math.isqrt(n)
    x = 0
    y = 0
    z = 0
    for i in range(1, t + 1):
        x += f_mod(i) * G_mod(n // i)
        y += g_mod(i) * F_mod(n // i)
        x %= mod
        y %= mod
    return (((x + y) % mod) - (F_mod(t) * G_mod(t) % mod) + mod) % mod


# for i in range(1, 7):
#     print(H_mod(i))

# %%
print(H(10 ** 15))

# %%
print(H_mod(10 ** 15))


