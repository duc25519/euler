#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# Parse the data in the network file

# In[2]:


from typing import List, Tuple, Any


# In[3]:


googol = 10 ** 100


# In[4]:


def parse_graph(l: List[str]) -> List[List[int]]:
    res: List[List[int]] = []
    for line in l:
        l = [int(i) for i in line.replace("-", str(googol)).split(",")]
        res.append(l)
    return res


# In[5]:


def sum_graph(graph: List[List[int]]) -> int:
    t = 0
    for i in graph:
        t += sum([j for j in i if j < googol])
    return t

sum_graph([[1]])



# In[6]:


graph = []
with open("./0107_network.txt") as file:
    graph = parse_graph(file.readlines())

print(len(graph))
print(len(graph[0]))


# The problem is essentially the [Minimum Spanning Tree Problem](https://www.geeksforgeeks.org/dsa/what-is-minimum-spanning-tree-mst/). Here we use [Kruskal's Algorithm](https://www.geeksforgeeks.org/dsa/kruskals-minimum-spanning-tree-algorithm-greedy-algo-2/) to solve: 

# Now we implement the DSU

# In[7]:


from typing import List, Any, Tuple

class DSU:
    def __init__(self, n: int) -> None:
        self.parent: List[int] = [i for i in range(n)]
        self.rank: List[int] = [1 for _ in range(n)]

    def find(self, n: int) -> int:
        if self.parent[n] == n: return n
        self.parent[n] = self.find(self.parent[n])
        return self.parent[n]

    def union(self, x: int, y: int) -> None:
        s1 = self.find(x)
        s2 = self.find(y)
        if s1 != s2:
            if self.rank[s1] < self.rank[s2]: self.parent[s1] = s2
            elif self.rank[s1] > self.rank[s2]: self.parent[s2] = s1 
            else: 
                self.parent[s2] = s1
                self.rank[s1] += 1



# In[8]:


def convert_graph_to_edge_list(graph: List[List[int]]) -> List[Tuple[int, int, int]]:
    assert len(graph) == len(graph[0])
    n = len(graph)
    res: List[Tuple[int, int, int]] = []
    for i in range(n):
        for j in range(n):
            res.append((i, j, graph[i][j]))
    return res

convert_graph_to_edge_list(graph)


# In[9]:


def kruskal(n: int, edges: List[Tuple[int, int, int]]) -> int:
    edges.sort(key = lambda x: x[2])
    dsu = DSU(n)
    cost: int = 0
    count: int = 0
    for e in edges:
        x, y, w = e
        if dsu.find(x) != dsu.find(y):
            dsu.union(x, y)
            cost += w
            count += 1
            if count == n - 1: break
    return cost

def kruskal_graph(graph: List[List[int]]):
    return kruskal(len(graph), convert_graph_to_edge_list(graph))

kruskal_graph(graph)


# In[10]:


def max_savings(graph: List[List[int]]):
    return sum_graph(graph) // 2 - kruskal_graph(graph)


# In[11]:


16 + 12 + 21 + 16 + 17 + 20 + 12 + 28 + 31 + 21 + 17 + 28 + 18 + 19 + 23 + 20 + 18 + 11 + 31 + 19 + 27 + 23 + 11 + 27


# In[ ]:





# In[12]:


s = """- 16	12	21	-	-	-
16	-	-	17	20	-	-
12	-	-	28	-	31	-
21	17	28	-	18	19	23
-	20	-	18	-	-	11
-	-	31	19	-	-	27
-,-,-,23,11,27,-""".replace("\t", ",").replace(" ", ",")


g_s = parse_graph(s.split("\n"))
sum_graph(g_s)


# In[13]:


max_savings(g_s)


# In[15]:


print("sum", sum_graph(graph))
print("kruskal", kruskal_graph(graph))
print("saving:", max_savings(graph))


# In[ ]:




