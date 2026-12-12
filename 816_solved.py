#!/usr/bin/env python
# coding: utf-8

# Algorithm: https://www.geeksforgeeks.org/dsa/closest-pair-of-points-using-divide-and-conquer-algorithm/

# In[2]:


import math


class PERNG:
    def __init__(self) -> None:
        self.s0 = 290797

    def get(self) -> int:
        a = self.s0
        self.s0 = pow(self.s0, 2, 50515093)
        return a

class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

def dist(a: Point, b: Point) -> float:
    return math.hypot(a.x - b.x, a.y - b.y)


# In[7]:


# init point
from typing import List


def generate_points(n: int) -> List[Point]:
    perng = PERNG()
    points: List[Point] = []
    for _ in range(n):
        x = float(perng.get())
        y = float(perng.get())
        points.append(Point(x, y))
    return points

for point in generate_points(14):
    print(point.x, point.y)


# In[9]:


def strip_closest(strip: List[Point], d: float) -> float:
    m = d

    # sort by y
    strip.sort(key=lambda point: point.y)
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if strip[j].y - strip[i].y >= m: break
            m = min(m, dist(strip[i], strip[j]))
    return m

def min_dist_util(points: List[Point], left: int, right: int) -> float:
    if right - left <= 2:
        m = float(10 ** 9)
        for i in range(left, right):
            for j in range(i + 1, right):
                m = min(m, dist(points[i], points[j]))
        return m

    mid = (left + right) // 2
    mid_x = points[mid].x

    dl = min_dist_util(points, left, mid)
    dr  = min_dist_util(points, mid, right)
    d = min(dl, dr)

    k = 0
    strip: List[Point] = []
    for i in range(left, right):
        if abs(points[i].x - mid_x) < d:
            strip.append(points[i])

    strip_dist = strip_closest(strip, d)
    return min(d, strip_dist)

def min_dist(points: List[Point]) -> float:
    n = len(points)
    points.sort(key = lambda point: point.x)
    return min_dist_util(points, 0, n)




# In[14]:


d = min_dist(generate_points(2000000))
round(d, 9)


# In[ ]:




