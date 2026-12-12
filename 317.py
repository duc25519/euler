#!/usr/bin/env python
# coding: utf-8

# Algorithm: https://en.wikipedia.org/wiki/Projectile_motion#Displacement
# 
# $$v_0 = 20 \\ \theta = 0 \\ g = 9.81$$
# 
# 
# YEP

# In[13]:


import math
v0 = 20
theta = 0
g = 9.81

vx = v0 * math.cos(theta)
vy = v0 * math.sin(theta)

print(f"vx = {vx}, vy = {vy}")


# Since $x = v_0t\cos{theta} = v_xt$ and $y = v_0t\sin{theta} - \frac{1}{2}gt^2 = v_yt - \frac{1}{2}gt^2 + 100 = 100 - \frac{1}{2}gt^2$ (since we're starting at $(0, 100)$)

# Anyways:
# 
# $$
# y = 100 - \frac{1}{2}gt^2 \\~\\
# \implies \frac{1}{2}gt^2 = 100 - y \\~\\
# \implies gt^2 = 200 - 2y \\~\\
# \implies t^2 = \frac{200 - 2y}{g} \\~\\
# \implies t = \sqrt{\frac{200 - 2y}{g}} \\~\\
# \implies x = f(y) = 20t = 20\sqrt{\frac{200 - 2y}{g}}
# $$
# 
# We integrate $f(y)^2$ from $0$ to $100$
# 

# In[17]:


import numpy as np
import matplotlib.pyplot as plt
y = np.linspace(0, 100, 10000)

x = 20 * np.sqrt((200 - 2 * y) / g)

plt.plot(x, y)
plt.xlabel("X")
plt.ylabel("Y")
plt.xlim(left=0)
plt.ylim(bottom=0)


# In[18]:


from scipy import integrate

vol = math.pi * integrate.quad(lambda y: 400 * (200 - 2 * y) / 9.81, 0, 100)[0]
print(round(vol, 4))

