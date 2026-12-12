#!/usr/bin/env python
# coding: utf-8

# In[37]:


from sympy import sieve

sieve._reset()

N = 100000

sieve.extend(N)
l = sieve._list

f = []
for p in l:
    for q in l:
        if p != q:
            w = (p ** 2) * (q ** 3)
            if "200" in str(w):
                f.append(str(w))
f.sort(key = lambda x: int(x))
len(f)


# In[38]:


from sympy.ntheory import isprime

def is_prime_proof(s: str) -> bool:
    def replace_digit_at(s: str, idx: int, b: int) -> str:
        assert 0 <= b <= 9
        v = list(s)
        v[idx] = str(b)
        return "".join(v)

    if int(s[-1]) % 2 == 0:
        for (i, v) in enumerate(s):
            for d in range(1, 10, 2):    
                x = replace_digit_at(s, i, d)
                if isprime(int(x)):  
                    return False
        return True

    for (i, v) in enumerate(s):
        for d in range(10):
            x = replace_digit_at(s, i, d)
            if isprime(int(x)): 
                return False
    return True

is_prime_proof("200")


# In[39]:


v = [i for i in f if is_prime_proof(i)]
len(v)


# In[40]:


v.sort(key = lambda x: int(x))
int(v[199])


# In[41]:


v


# In[42]:


from math import isqrt
from sympy import primepi, primerange, integer_nthroot
def A143610(n):
    def bisection(f, kmin=0, kmax=1):
        while f(kmax) > kmax: kmax <<= 1
        kmin = kmax >> 1
        while kmax-kmin > 1:
            kmid = kmax+kmin>>1
            if f(kmid) <= kmid:
                kmax = kmid
            else:
                kmin = kmid
        return kmax
    def f(x): return n+x-sum(primepi(isqrt(x//p**3)) for p in primerange(integer_nthroot(x, 3)[0]+1))+primepi(integer_nthroot(x, 5)[0])
    return bisection(f, n, n)

A143610(100)


# In[ ]:




