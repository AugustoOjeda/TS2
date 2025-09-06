# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 19:43:07 2025

@author: Augusto
"""
import numpy as np
import matplotlib.pyplot as plt
N = 150
R = 1.0      
C = 1.5      
T = 0.01     
n = 0
delta=np.zeros(N)
delta[0]=1
P=np.zeros(N, dtype=float)
alpha = 1 - T/(R*C)
beta = T/C
while n < N-1:
    Qn = delta[n]
    P[n+1] = alpha * P[n] + beta * Qn
    n += 1

print("alpha =", alpha)
print("beta =", beta)
tt = np.arange(N)
plt.xlabel("índice n")
plt.ylabel("amplitud h[n]")
plt.title("Respuesta al impulso del sistema")
plt.stem(tt,P)
  