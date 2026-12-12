#!/usr/bin/env python
# coding: utf-8

# In[7]:


s = open("./0067_triangle.txt").read()

print(s)


# Algorithm: Same as problem 18.

# In[8]:


l = [[int(j) for j in i.split()] for i in s.split("\n") if len(i) > 0]
dp = [[0 for _ in range(len(i))] for i in l]
# print(l)
# print(dp)


# In[9]:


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


# In[10]:


max(dp[-1])


# In[ ]:




