#!/usr/bin/env python
# coding: utf-8

# source from: https://colab.research.google.com/github/MarkusThill/MarkusThill.github.io-jupyter/blob/main/2024_12_16_pe_200p58.ipynb#scrollTo=Z7AmfG0qX_v1
# 
# 

# # Fast Computation of the Lagged Fibonacci Generator
# 
# We define the sequence of a lagged Fibonacci generator as:
# 
# $$
# S_n = \begin{cases}
#       1, & 0 \le n < D \\
#       S_{n-D} + S_{n - D+1} \pmod m, & n \ge D
#    \end{cases},
# $$
# 
# where $m \in \mathbb{N}^+$ is a modulus larger than 1.
# 

# # Faster Implementation
# 
# However, the above approach quickly becomes infeasible once the values of $n$ get larger. In this case, a more efficient implementation is necessary. Although it may not be the most efficient approach, we choose to compute $S_n$ using a binary & modular exponentiation algorithm, which can efficiently compute powers of a matrix $\mathbf Q$. The core idea is to obtain $S_n$ by means of a multiplication $\mathbf Q \cdot \mathbf s_{n-1}$, where $\mathbf Q \in \mathbb{N}^{D \times D}$ and $\mathbf s_{n-1} = \begin{bmatrix} S_{n-D} & \ldots & S_{n-2} & S_{n-1}\end{bmatrix}^\mathsf{T} \in \mathbb{N}^D$.
# 
# For example, for $D = 5$, we compute $S_n$ using the matrix $\mathbf Q$ and vector $\mathbf s_{n-1}$ as follows:
# 
# $$
# \mathbf s_n = \left[\begin{matrix}
# 0 & 1 & 0 & 0 & 0 \\
# 0 & 0 & 1 & 0 & 0 \\
# 0 & 0 & 0 & 1 & 0 \\
# 0 & 0 & 0 & 0 & 1 \\
# 1 & 1 & 0 & 0 & 0
# \end{matrix}\right]
# \left[\begin{matrix}
# S_{n-5} \\
# S_{n-4} \\
# S_{n-3} \\
# S_{n-2} \\
# S_{n-1}
# \end{matrix} \right] =
# \left[\begin{matrix}
# S_{n-4} \\
# S_{n-3} \\
# S_{n-2} \\
# S_{n-1} \\
# S_{n-5} + S_{n-4}
# \end{matrix} \right], \quad n \geq D.
# $$
# 
# The two ones in the last row of $\mathbf Q$ correspond to the lagged sum $S_{n-D} + S_{n-D+1}$, while the diagonal of ones results in a delay operation. The trick now is that we can compute $\mathbf s_n$, $\mathbf s_{n+1}$, $\mathbf s_{n+2}$, etc., by repeatedly multiplying $\mathbf s_{n-1}$ with the matrix $\mathbf Q$:
# 
# $$
# \begin{align}
# \mathbf s_{n} &= \mathbf Q \mathbf s_{n-1}, \\
# \mathbf s_{n+1} &= \mathbf Q \mathbf s_{n} = \mathbf Q^2 \mathbf s_{n-1}, \\
# \vdots \quad & \\
# \mathbf s_{n+k} &= \mathbf Q \mathbf s_{n+k-1} = \mathbf Q^{k+1} \mathbf s_{n-1},
# \end{align}
# $$
# 
# with $n \geq D, \, k \geq 0$.
# 
# Hence, we have:
# 
# $$
# \mathbf s_{D} = \mathbf Q \cdot \mathbf 1,
# $$
# 
# since $\mathbf s_{D-1} = \mathbf 1$, where $\mathbf 1$ is a $D$-dimensional vector containing only the value 1 in each row.
# 
# Thus:
# 
# $$
# \mathbf s_{n} = \mathbf Q^{n-D+1} \cdot \mathbf 1, \quad n \geq D.
# $$
# 

# In[2]:


import numpy as np
import sympy
from typing import Tuple
from collections.abc import Callable
import time

def fast_lfib(D: int, m: int) -> Tuple[Callable[[int], int], numpy.ndarray]:
    """
    Creates a fast Lagged Fibonacci Generator (LFG) using matrix exponentiation.

    Args:
        D (int): The lag period of the generator. Must be >= 2.
        m (int): The modulus to apply for generating the sequence. Must be > 0.
        xp: The array library to use for computation (e.g., `numpy` or `cupy`).
            Defaults to `numpy`.

    Returns:
        Tuple[Callable[[int], int], numpy.ndarray | cupy.ndarray]:
            - A generator function that computes $S_n$ efficiently.
            - The transformation matrix $\mathbf{Q}$ used for matrix exponentiation.

    Examples:
        >>> generator, Q = fast_lfib(5, 100, xp=numpy)
        >>> S_n = generator(10)
        >>> print(S_n)
    """
    Q = np.zeros((D, D), dtype=np.int64)
    Q[-1, 0] = 1
    Q[-1, 1] = 1

    i, j = 0, 1
    while j < D:
        Q[i, j] = 1
        i, j = i + 1, j + 1

    def fast_pow(A: np.ndarray, p: int, m: int) -> np.ndarray:
        """
        Computes $A^p \mod m$ using binary exponentiation.

        Args:
            A (numpy.ndarray | cupy.ndarray): The input matrix.
            p (int): The power to raise the matrix to. Must be >= 0.
            m (int): The modulus to apply. Must be > 0.

        Returns:
            numpy.ndarray | cupy.ndarray: The result of $A^p \mod m$.
        """
        res = np.eye(A.shape[0], dtype=np.int64)
        while p > 0:
            if (p & 1) > 0:
                res = (res @ A) % m
            p //= 2
            A = (A @ A) % m
        return res

    def generator(n: int) -> int:
        """
        Computes the $n$th term in the Lagged Fibonacci sequence.

        Args:
            n (int): The index of the term to compute. Must be >= D.

        Returns:
            int: The value of $S_n \mod m$.
        """
        SS = fast_pow(Q, n - D + 1, m)
        return int(SS[-1, :].sum() % m)

    return generator, Q


# In[4]:


D = 5
n = 2**10+5
m = 1234567891011

gen, Q = fast_lfib(D=D, m=m)
print("Lagged Fibonacci Matrix Q:")
sympy.Matrix(Q) # .get() only required for cupy
# sympy.print_latex(sympy.Matrix(Q.get()))


# In[5]:


start = time.time()
S = gen(n)
print("Time needed (in seconds):", time.time() - start)
print(f"Solution for S_{n} (mod {m}) is {S}")


# ## Final Example: Compute $S_n$ with a large value of $n$ and $D$

# In[ ]:


D = 2000
n = 10**18
m = 20092010

gen, Q = fast_lfib(D=D, m=m)

start = time.time()
S = gen(n)
print("Time needed (in seconds):", time.time() - start)
print(f"Solution for S_{n} (mod {m}) is {S}")


# In[ ]:




