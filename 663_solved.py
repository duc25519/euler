#!/usr/bin/env python
# coding: utf-8

# Algorithm: see https://www.geeksforgeeks.org/dsa/range-query-largest-sum-contiguous-subarray/

# In[2]:


from dataclasses import dataclass

@dataclass
class Node:
    sum: int = 0
    prefixsum: int = 0
    suffixsum: int = 0
    maxsum: int = 0

def merge(left: Node, right: Node) -> Node:
    res = Node()
    res.sum = left.sum + right.sum
    res.prefixsum = max(left.prefixsum, left.sum + right.prefixsum)
    res.suffixsum = max(right.suffixsum, right.sum + left.suffixsum)
    res.maxsum = max(res.prefixsum, res.suffixsum, left.maxsum, right.maxsum, left.suffixsum + right.prefixsum)
    return res




# In[8]:


from functools import cache
INT_MIN = -(2 ** 64)
class SubarraySumQuery:
    def __init__(self, n: int):
        self.n = n
        self.arr= [0 for _ in range(n)]
        self.tree: list[Node] = [Node() for _ in range(4 * self.n)]
        self.build(0, self.n - 1, 0)

    def build(self, low: int, high: int, index: int) -> None:
        if low == high:
            self.tree[index] = Node()
            self.tree[index].sum = self.arr[low]
            self.tree[index].prefixsum = self.arr[low]
            self.tree[index].suffixsum = self.arr[low]
            return
        mid = (low + high) // 2 
        self.build(low, mid, 2 * index + 1)
        self.build(mid + 1, high, 2 * index + 2)
        self.tree[index] = merge(self.tree[2 * index + 1], self.tree[2 * index + 2])

    def updateUtil(self, index: int, low: int, high: int, idx: int, value: int) -> None:
        if low == high:
            self.tree[index] = Node(value, value, value, value)
            return
        mid = (low + high) // 2
        if idx <= mid: 
            self.updateUtil(2 * index + 1, low, mid, idx, value)
        else: 
            self.updateUtil(2 * index + 2, mid + 1, high, idx, value)
        self.tree[index] = merge(self.tree[2 * index + 1], self.tree[2 * index + 2])

    def queryUtil(self, index: int, low: int, high: int, l: int, r: int) -> Node:
        if r < low or high < l:
            return Node(INT_MIN, INT_MIN, INT_MIN, INT_MIN)

        if l <= low and high <= r:
            return self.tree[index]
        mid = (low + high)  // 2
        if l > mid:
            return self.queryUtil(2 * index + 2, mid + 1, high, l, r)
        if r <= mid:
            return self.queryUtil(2 * index + 1, low, mid ,l, r)

        left = self.queryUtil(2 * index + 1, low, mid, l, r)
        right = self.queryUtil(2 * index + 2, mid + 1, high, l, r)
        return merge(left, right)

    def S(self, l: int) -> int:
        res: list[int] = []
        @cache
        def tri(a: int) -> int:
            if a <= 1: return 0
            elif a == 2: return 1
            return (tri(a - 1) % self.n + tri(a - 2) % self.n + tri(a - 3) % self.n) % self.n

        for i in range(1, l + 1):
            z = tri(2 * i - 2) % self.n
            p = tri(2 * i - 1) % self.n
            self.arr[z] += 2 * p - self.n + 1

            self.updateUtil(0, 0, self.n -1, z, self.arr[z])
            res.append(self.queryUtil(0, 0, self.n - 1, 0, self.n - 1).maxsum)
        # print(res)
        return sum(res)

s = SubarraySumQuery(5)
print(s.S(6))


# In[9]:


print(SubarraySumQuery(107).S(1000))


# In[ ]:


s1 = SubarraySumQuery(10_000_003)
s2 = SubarraySumQuery(10_000_003)

print(s1.S(10200000) - s2.S(10000000))


# In[ ]:




