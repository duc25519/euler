#!/usr/bin/env python
# coding: utf-8

# In[5]:


# digits are little endian (smallest digit goes first), you'll see why soon enough

class IntBase:
    def __init__(self, n: int, digits: list[int]):
        assert all(0 <= digit < n for digit in digits)
        self.digits = digits
        self.n = n

    def __int__(self) -> int:
        t = 0
        i = 1
        for digit in self.digits:
            t += digit * i
            i *= self.n
        return t

    def to_base(self, n: int) -> IntBase:
        z = int(self)
        l = []
        while z > 0:
            l.append(z % n)
            z //= n
        return IntBase(n, l)

int(IntBase(10, [1, 2, 3]).to_base(12))



# In[13]:


def is_super_pandigital(n: int, b: int) -> int:
    digits = [int(i) for i in str(n)][::-1] # lazy construction
    N = IntBase(10, digits)
    for i in range(2, b):
        v = N.to_base(i)
        q = [False for _ in range(i)]
        for j in v.digits:
            q[j] = True
        if not all(q): 
            # print(f"failed base {i}")
            return False
    return True

assert is_super_pandigital(978, 5)
assert is_super_pandigital(1093265784, 10)




# In[15]:


import itertools
b = 10
pan_digits = [i for i in range(b - 1, -1, -1)] # smallest digit go first

x = 0
y = 0
s = set()


for i in itertools.permutations(pan_digits):
    v = int(IntBase(b, list(i)))
    if is_super_pandigital(v, b):
        s.add(v)

l = list(s)
l.sort()
print(sum(l[:10]))


# In[ ]:




