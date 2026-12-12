#!/usr/bin/env python
# coding: utf-8

# In[1]:


import itertools
# for i in itertools.product([1, 2, 3], [4, 5, 6], [7, 8, 9]):
#     print(i)


# Algorithm: basically a giant search over all possible expressions

# In[26]:


def generate_rpn():
    for i in itertools.product("abcd+-*/", repeat=7):
        yield "".join(i)

def is_valid_rpn(s: str) -> bool:
    st = []
    v = set()
    t = 0
    for c in s:
        if c.isalpha():
            v.add(c)
            t += 1
            if len(v) > 4:
                return False
            st.append(c)
        else:
            if len(st) < 2:
                return False
            a, b = st[-2], st[-1]
            for _ in range(2): st.pop()
            st.append(str(a) + c + str(b))
    return t == 4 and len(v) == 4 

expressions = []
for expr in generate_rpn():
    if is_valid_rpn(expr):
        expressions.append(str(expr))
len(expressions)


# In[27]:


expressions[10 ** 3]


# Then evaluate all of them at all integers, and find the min value

# In[31]:


import math

def postfix_eval(l: list[str]) -> float:
    st = []
    for i in l:
        if i.isnumeric():
            st.append(int(i))
        else:
            try:
                a, b = st[-2], st[-1]
            except:
                return -(10 ** 9)
            st.pop()
            st.pop()
            if i == "+": st.append(a + b)
            elif i == "-": st.append(a - b)
            elif i == "*": st.append(a * b)
            elif i == "/": 
                if math.isclose(b, 0): return -(10 ** 9)
                st.append(a / b)

    return int(st[0]) if math.isclose(float(st[0]), int(st[0])) else float(st[0])

l = "1 2 3 4 + + +".split()
postfix_eval(l)


# In[35]:


def int_expressible(a: int, b: int, c: int, d: int) -> list[int]:
    print(a, b, c, d)
    r: set[int] = set()
    for expr in expressions:
        l = list(expr.replace("a", str(a)).replace("b", str(b)).replace("c", str(c)).replace("d", str(d)))
        # print(l)

        v = postfix_eval(l)
        if v > 0 and math.isclose(v, int(v)):
            r.add(int(v))
    # print(r)
    return list(r)

int_expressible(1, 5, 6, 7)


# In[36]:


def mex(l: list[int]) -> int:
    t = 0
    while True:
        t += 1
        if t not in l:
            return t

mex(int_expressible(1, 2, 3, 4))


# In[37]:


a0, b0, c0, d0 = 0, 0, 0, 0
t = 0
for i in itertools.combinations(range(1, 10), 4):
    a, b, c, d = i
    l = int_expressible(a, b, c, d)
    z = mex(l)
    print(f"Possible ints: {l}\nn = {len(l)}")
    print(f"z = {z}\n") 
    if z > t:
        # print(a, b, c, d)
        a0, b0, c0, d0 = a, b, c, d
        t = z
        print(f"Updated: t = {t}")




# In[38]:


# GUYS i HAVE FREE WILLL

a0, b0, c0, d0


# In[ ]:




