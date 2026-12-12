#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# ALgorithm: MONTE-CARLO SIMULATION!!!!

# In[7]:


import numpy as np
import secrets
import random

np.set_printoptions(precision=12)


balls = []
for i in range(7):
    for j in range(10):
        balls.append(i)

t= 0
epochs = 10 ** 8
bin_size = 10 ** 4

bins = []

for _ in range(epochs // bin_size):
    samples = []
    for _j in range(bin_size):
        sample = random.sample(balls, k = 20)
        samples.append(len(set(sample)))
    a = np.average(samples)
    print(f"Bin #{_}: avg = {a}")

np.average(bins)




# 
