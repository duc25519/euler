#!/usr/bin/env python
# coding: utf-8

# In[6]:


def digital_root(n: int) -> int:
    t = 0
    while n > 0:
        t += n % 10
        n //= 10
    return t

def digital_root_sequence(n: int) -> list[int]:
    l = [n]
    while l[-1] >= 10:
        l.append(digital_root(l[-1]))
    return l

digital_root_sequence(137)


# Bitwise operations!
# 
# We know that each number has $7$ segments, 3 horizontal, 4 vertical. We can use a has-a-segment check for the number by checking the bit. 
# 
# In particular, let's define the first 3 bits to be the horizontals (top, middle, bottom), and the last 4 bits to be the verticals (top left, top right, bottom left, bottom right).
# 
# We'll also define a symbol "e" for empty. 

# In[7]:


# bitwise operations!
segments: dict[str, int] = {
    "e": int("0b0000000", 2),
    "0": int("0b1011111", 2),
    "1": int("0b0000101", 2),
    "2": int("0b1110110", 2),
    "3": int("0b1110101", 2),
    "4": int("0b0101101", 2),
    "5": int("0b1111001", 2),
    "6": int("0b1111011", 2),
    "7": int("0b1001101", 2),
    "8": int("0b1111111", 2),
    "9": int("0b1111101", 2),
}

popcounts = {
    i: v.bit_count() for i, v in segments.items()
}

popcounts


# In[8]:


def sam(n: int) -> int:
    l = digital_root_sequence(n)
    t = 0
    for i in l:
        s = str(i)
        for j in s:
            t += popcounts[j] * 2
    return t

def qax(n: int, debug: bool = False) -> int:
    l = [str(i) for i in digital_root_sequence(n)]
    l = l + ["e"]
    t = sum(popcounts[j] for j in l[0]) # to turn on the initial pixels
    # print(l)
    if debug: print(f"Init: {t} flips")
    for i in range(len(l) - 1):
        if debug: print(f"Transition i = {i}")
        a = l[i]
        b = l[i + 1]
        m = max(len(a), len(b))
        a = a.rjust(m, "e")
        b = b.rjust(m, "e")
        z = 0
        for j in range(m):
            # yeah, we just need to find number of flips, so we use the XOR. 
            # It will count the amount of changes (aka flips), and skips the segments that remain.
            pc = (segments[a[j]] ^ segments[b[j]]).bit_count()
            flip_conv = pc
            if debug: print(a[j], b[j], f"{flip_conv} flips")
            z += flip_conv
        t += z
        # print(f"{l[i]} -> {l[i + 1]}: {z} flips")
    return t

n = 137
print(f"sam: {sam(n)}")
print(f"max: {qax(n)}")


# In[9]:


from sympy import primerange

t = 0

for d, i in enumerate(primerange(10 ** 7, 2 * 10 ** 7)):
    s, q = sam(i), qax(i)
    # if d % 100 == 0:
    print(i, s, q)
    t += (s - q)
t


# In[ ]:





# In[ ]:




