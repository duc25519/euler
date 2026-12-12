#!/usr/bin/env python
# coding: utf-8

# In[17]:


s = """75
95 64
17 47 82
18 35 87 10
20 04 82 47 65
19 01 23 75 03 34
88 02 77 73 07 63 67
99 65 04 28 06 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 04 68 89 53 67 30 73 16 69 87 40 31
04 62 98 27 23 09 70 98 73 93 38 53 60 04 23"""

print(s)


# We note that the shape is actually a staircase when pasted. Using the matrix shape, we can define the $j$-th element at the $i$-th row $l[i][j]$.
# 
# For every number in the pyramid, it either has one number above to the right (it lies at the outer left edge). However, in the staircase representation, this above number lies directly above the number, therefore it is $l[i-1][j]$. If it lies on the outer right edge, it can also have one element above it to the left, which is represented by $l[i - 1][j - 1]$. And if it lies in the middle, it have both.

# We can use dynamic programming for this problem.

# In[18]:


l = [[int(j) for j in i.split()] for i in s.split("\n") if len(i) > 0]
dp = [[0 for _ in range(len(i))] for i in l]
print(l)
print(dp)


# In[19]:


dp[0][0] = l[0][0]
for i in range(1, len(l)):
    for j in range(len(l[i])):
        if j == 0:
            dp[i][j] = l[i][j] + dp[i - 1][j]
        elif j == len(l[i]) - 1:
            dp[i][j] = l[i][j] + dp[i - 1][j - 1]
        else:
            dp[i][j] = l[i][j] + max(dp[i - 1][j], dp[i - 1][j - 1])

dp


# In[20]:


max(dp[-1])


# In[ ]:




