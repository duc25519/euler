#!/usr/bin/env python
# coding: utf-8

# Convert the C++ snippet from https://codeforces.com/blog/entry/54150 to Python:
# 

# In[9]:


from collections.abc import Callable
class PrefixMul:
    def __init__(self, p_f: Callable[[int], int], p_g: Callable[[int], int], p_c: Callable[[int], int], n: int = 0, th: int = 0) -> None:
        self.p_f = p_f
        self.p_g = p_g
        self.inv = p_g(1)
        self.p_c = p_c
        self.n = n
        self.th = th 
        self.mem: dict[int, int] = {}

    def calc(self, x: int) -> int:
        if x <= self.th:
            return self.p_f(x)
        d = self.mem.get(x)
        if d is not None: return d
        ans = 0
        i = 2
        while i <= x:
            la = x // (x // i)
            ans = ans + (self.p_g(la) - self.p_g(i - 1) ) * self.calc(x // i)
            i = la + 1
        ans = self.p_c(x) - ans 
        ans //= self.inv
        self.mem[x] = ans
        return ans

    def solve(self, n: int, th: int | None = None) -> int:
        if n <= 0:
            return 0
        self.n = n
        if th is None:
            self.th = int(n ** (2 / 3))
        return self.calc(n)





# In[7]:


# sum of totients
from sympy import sieve

sieve._reset()
sieve.extend(1000)
l = list(sieve.totientrange(1, 10001))


# In[10]:


def make_phi_prefix(n: int) -> list[int]:
    l = [0]
    for i in sieve.totientrange(1, n + 1):
        l.append(l[-1] + i)
    return l 

threshold = 10 ** 5

phi_prefix_table = make_phi_prefix(threshold)

def phi_prefix(x: int) -> int:
    return phi_prefix_table[x]


# In[14]:


pg: Callable[[int], int] = lambda x: x
pc: Callable[[int], int] = lambda x: x * (x + 1) //  2

solver = PrefixMul(
    phi_prefix,
    pg,
    pc,
)

n = 10 ** 6
answer = solver.solve(n, int(n ** (2 / 3)))
answer


# In[15]:


t = 0
for i in sieve.totientrange(1, 10 ** 6):
    t += i
t


# In[ ]:




