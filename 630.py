#!/usr/bin/env python
# coding: utf-8

# In[1]:


import genericpath
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

class Generator:
    def __init__(self) -> None:
        self.s = 290797
        self.M = 50515093

    def get(self) -> int:
        self.s = (self.s * self.s) % self.M 
        return self.s

    def generate_point(self) -> Point:
        a  = self.get()
        b = self.get()
        return Point((a % 2000) - 1000, (b % 2000) - 1000)\

g = Generator() 
for _ in range(3):
    print(g.generate_point())



# In[ ]:




