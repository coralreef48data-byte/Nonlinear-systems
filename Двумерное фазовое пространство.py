#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Двумерное фазовое пространство"""

import matplotlib.pyplot as plt
import numpy as np


# правые части
def v_1(x, y):
    k = 5
    a = 1
    return k*x - a*x*y #y

def v_2(x, y):
    l = 5
    b = 1
    return -l*y + b*x*y #-np.sin(x)

# Данные
y_0, y_end = 0, 15
x_0, x_end = 0, 15
y_num = 11
x_num = 11


Y, X = np.mgrid[y_0:y_end:y_num*1j, x_0:x_end:x_num*1j]
U = v_1(X, Y)
V = v_2(X, Y)

# построение figure.Figure
fig, ax = plt.subplots(figsize=(7, 7), dpi=300)


#axs[0].set_xlim([-0.01, 0.01])
# ax.grid(True)
# ax.set_title('Title')

# фазовое пространство
ax.quiver(X, Y, U, V, color='orange', angles='xy', 
              scale=None, scale_units='width',
              headwidth=3, headlength=5, headaxislength=4.5)

ax.streamplot(X, Y, U, V, density=0.2, linewidth=None, color=None, 
              cmap=None, norm=None, arrowsize=1, arrowstyle='-|>', 
              minlength=0.1, transform=None, zorder=None, 
              maxlength=4.0, integration_direction='both', 
              broken_streamlines=False)
# ax.plot(Z[0], Z[1], color='blue', marker=None)


