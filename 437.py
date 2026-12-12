#!/usr/bin/env python
# coding: utf-8

# Algorithm: based on https://www.researchgate.net/publication/267055883_A_note_on_Fibonacci_primitive_roots
# https://web.archive.org/web/20240215052959/https://www.fq.math.ca/Scanned/30-4/brison.pdf
# 
# Check if $p = 60k - 1$ and $q = 30k - 1$

# hey Đức, from the past. 
# 
# I admit, I am not that much better at math than you. I just have more ideas. They happen to work out.
# 
# Like this problem: What if we just do $a^2 - a - 1 = 0 \pmod p$?
# 
# Discrimanent $delta = 1^2 - 4 * 1 * -1 = 5$
# 
# Solution: $\frac{1 \pm \sqrt{5}}{2}$. So the prime must exist a modular $\sqrt{5}$ over it.

# In[9]:


z = 2
any(i ** 2 % z == 5 for i in range(z))


# Are you ready? 

# update: well sympy is goated

# In[ ]:


from sympy.ntheory.residue_ntheory import sqrt_mod, is_primitive_root, sqrt_mod_iter

def fibo_roots(p: int) -> list[int]:
    # z = sqrt_mod(5, p, all_roots=True)

    return [(1 + i) * pow(2, -1, p) % p for i in sqrt_mod_iter(5, p)]

fibo_roots(11)


# In[15]:


def has_fibo_primtive_root(p: int) -> bool:
    if p < 3: return False
    return any(is_primitive_root(i ,p) for i in fibo_roots(p))

has_fibo_primtive_root(11)


# In[16]:


from sympy import sieve
sieve._reset()

t = 0
for p in sieve.primerange(2, 10 ** 4):
    if has_fibo_primtive_root(p):
        t += p
t


# In[18]:


from sympy import sieve
sieve._reset()

t = 0
for p in sieve.primerange(2, 10 ** 8):
    if has_fibo_primtive_root(p):
        print(p)
        t += p
t


# In[ ]:




