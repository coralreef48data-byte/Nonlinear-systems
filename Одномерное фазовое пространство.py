#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Одномерное фазовое пространство"""

import matplotlib.pyplot as plt
import numpy as np

# dx/dt = v(x)

# v(x, t):
def v(x, t):
    c = 0.25
    p = 0.3
    return (1-x)*x-p*x

# Данные
x_0, x_end = 0, 1
t_0, t_end = 0, 20
x_num = 11
t_num = 11
d_num = 11

X, T = np.mgrid[x_0:x_end:x_num*1j, t_0:t_end:t_num*1j]
U = np.ones(np.shape(X))
V = v(X, T)

# построение figure.Figure
fig, axs = plt.subplots(1, 2, figsize=(10, 7), dpi=300, width_ratios=[1, 5])

# векторное поле/фазовое пространство
axs[0].vlines(x_0, x_0, x_end, color='black', linewidths=[0.5], zorder=0)
axs[0].quiver(np.zeros((d_num, 1)), np.linspace(x_0, x_end, d_num),
              np.zeros((d_num, 1)), v(np.linspace(x_0, x_end, d_num), t_0),
              scale=1, scale_units='width',
              angles='xy', color='red', zorder=1,
              width=0.05, headwidth=2, 
              headlength=2, headaxislength=2)

# axs[0].set_xlim([-0.01, 0.01])
# ax.grid(True)
# ax.set_title('Title')

# поле направлений
axs[1].quiver(T, X, U, V, color='orange', angles='xy', 
              scale=None, scale_units='width',
              headwidth=0, headlength=0, headaxislength=0)

axs[1].streamplot(T, X, U, V, density=0.2, linewidth=None, color=None, 
              cmap=None, norm=None, arrowsize=1, arrowstyle='-|>', 
              minlength=0.1, transform=None, zorder=None, 
              maxlength=4.0, integration_direction='both', 
              broken_streamlines=False)


