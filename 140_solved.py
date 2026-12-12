#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# 

# $Algorithm: use something like Problem 137.  Moreover, since the series is different, we have to use a different way. Luckily, [Codeforces already has the formula for us](https://codeforces.com/blog/entry/77468):
# 
# $$
# F(x) - f_0x^0 - f_1x^1 = x(F(x) - f_0x^0) + x^2F(x)
# $$
# 
# We abbreviate $F(x) = F$, and simplify the formula:
# 
# $$
# F - (f_0 + f_1x) = x(F - f_0) + x^2F
# $$
# 
# Now we can expand to solve for $F$ as a variable of the constant $x$ (After all, because it's $F(x)$, so $F$ depends on $x$, not $x(F)$)
# 
# $$
# \begin{gather}
# F - (f_0 + f_1x) = x(F - f_0) + x^2F \\\\
# \Rightarrow F - (f_0 + f_1x) = xF - xf_0 + x^2F \\\\
# \Rightarrow F - xF - x^2F = f_0 + (f_1 - f_0)x \\\\
# \Rightarrow F(1 - x - x^2) = f_0 + (f_1 - f_0)x \\\\
# \Rightarrow F = \frac{f_0 + (f_1 - f_0)x}{1 - x - x^2}
# \end{gather}
# $$
# 
# With that we only need to solve for $G_0$, since $G_1 = 1$. We use the formula:
# 
# $$G_2 = G_1 + G_0 \Rightarrow G_0 = G_2 - G_1 = 4 - 1 = 3$$
# 
# And so we obtain $$F = \frac{3-2x}{1-x-x^2}$$
# 
# But we're not done yet, in fact we note:
# 
# $$
# \begin{matrix}
# F(x) = \sum_{i=0}^\infty G_ix^i & A_G(x) = \sum_{i=1}^\infty G_ix^i
# \end{matrix}
# $$
# 
# And so 
# $$
# \displaystyle{A_G(x) = F(x) - G_0x^0 = F(x) - 3 = \frac{-3x^2 - x}{x^2 + x - 1}}
# $$
# But since the problem only concerns values of rational $x$ such that $A_G(x)$ is an integer, we might as well consider the value of $F$ being an integer, and subtract $3$ later. (trust me, without this, computation is impossible)

# Now we need to actually see where $A_G$ is an integer. We can assume $A_G = n \in \mathbb{N}$, and
# 
# $$
# \begin{gather}
# \frac{-3x^2 - x}{x^2 + x - 1} = n \\
# -3x^2 - x = nx^2 + nx - n \\
# (n + 3)x^2 + (n + 1)x - n = 0
# \end{gather}
# $$
# 
# We have 
# 
# $$
# \Delta = (n + 1)^2 + 4(n + 3)n = 5n^2 + 14n + 1
# $$
# 
# and that means $\Delta$ is always positive, and again, it's bounded

# But also same as problem 137 since the delta is bounded between $2n$ and $3n$, so we let $\Delta = 2n + k$ again...

# In[2]:


def is_square(n: int) -> int:
    a = math.isqrt(n)
    return a if a * a == n else -1

k_list = []
t = 20
i = 1
while t > 0:
    i += 1
    v = (5 * i * i + 14 * i + 1)
    if is_square(v) > 0:
        t -= 1
        k = is_square(v) - 2*i
        print("n =", i, ", sqrt(5n^2 + 14n + 1)", is_square(v), ", k =", k)
        k_list.append(k)
print(k_list)


# so apparently ChatGPT analyzed the difference and found that the difference is either a fibonacci number or twice a fibo number

# In[5]:


def partial_sub(l: list[int]) -> list[int]:
    d = []
    for i in range(len(l) - 1):
        d.append(l[i + 1] - l[i])
    return d

d = partial_sub(k_list)
d


# In[6]:


b = d.copy()
# now if we do the thing
for i in range(len(d)):
    if i % 2 == 1:
        d[i] //= 2
# and
print(d)


# In[13]:


def fib_array(n: int) -> int:
    l = [1, 1]
    for _ in range(n - 2):
        l.append(l[-1] + l[-2])
    return l

print(fib_array(100)[::2])


# BINGO!!!!!

# In[19]:


def construct_d(n: int) -> list[int]:
    l = fib_array(n * 2)[::2]
    for i in range(len(l)):
        if i % 2 == 1:
            l[i] *= 2
    return l

construct_d(20)


# So now we can construct the distance array $d$, we can construct $k$ from the beginning

# In[21]:


def construct_k(n: int) -> list[int]:
    d = construct_d(n - 1)
    l = [3]
    for i in d:
        l.append(l[-1] + i)
    return l

construct_k(20) == k_list
print(construct_k(20))


# we can now construct the k array 

# In[23]:


k_30 = construct_k(30)
print(k_30)


# and solve for n:
# 
# $$
# \begin{gather}
# 5n^2 + 14n + 1 = (2n + k)^2 = 4n^2 + 4nk + k^2 \\
# \Rightarrow n^2 + (14 - 4k)n + (1 - k^2) = 0\\
# \end{gather}
# $$
# 
# and then we solve it like any quadratic eq, taking solution

# In[29]:


def delta(k: int) -> int:
    return  (14 - 4 * k) ** 2 - 4 * 1 * (1 - k*k)

k_50 = construct_k(50)
def nugget(n: int):
    k = k_50[n]
    return (4*k - 14 + is_square(delta(k))) // 2

for i in range(20):
    print(nugget(i))


# In[30]:


# DONE!!!!!
t = 0
for i in range(30):
    t += nugget(i)
t


# In[ ]:




