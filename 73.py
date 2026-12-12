#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math


# In[ ]:


class Fraction:
	def __init__(self, a: int, b: int) -> None:
		self.a = a
		self.b = b

	def reduced(self) -> "Fraction":
		k = math.gcd(self.a, self.b)
		return Fraction(self.a // k, self.b // k)

	def __eq__(self, other: "Fraction") -> bool:
		f = self.reduced()
		g = other.reduced()

		pass

