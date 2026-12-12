#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math

l = [pow(i, i, 250) for i in range(1, 250250 + 1)]
print(l[:10])
print(l[-10:])


# algorithm: https://www.geeksforgeeks.org/dsa/number-of-subsets-with-sum-divisible-by-m/
# 
# yeah I just steal it

# In[4]:


len(str((2 ** 64) % (10 ** 16)))


# In[ ]:


# Python code for above approach

# Function to find the required count
def findCnt(arr, n, m):
    dp = [0] * m
    dp[0] = 1

    # Fill the table using DP
    for i in range(n):
        next_dp = [0] * m

        for j in range(m):
            # added a modulo hể
            next_dp[j] = (dp[j] + dp[(j - arr[i] + m) % m]) % (10 ** 16)

        dp = next_dp

    # Print the final answer
    return dp[0] - 1

# Driver Code
arr = l.copy()
n = len(arr)
m = 250

# Function call
print(str(findCnt(arr, n, m))[-16:])


# In[ ]:




