#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Полярные координаты"""

import matplotlib.pyplot as plt
import numpy as np

r = np.arange(0, 2, 0.01)
theta = 2 * np.pi * r

fig, ax = plt.subplots(figsize=(5, 5), dpi=300,
                       subplot_kw={'projection': 'polar'})
ax.plot(theta, r)
ax.set_rmax(2)
ax.set_rticks([0.5, 1, 1.5, 2])  # Less radial ticks
ax.set_rlabel_position(-22.5)  # Move radial labels away from plotted line
ax.grid(True)

ax.set_title("A line plot on a polar axis", va='bottom')
plt.show()

""" 

"""

#%%

fig, ax = plt.subplots(figsize=(5, 5), dpi=300)
X = r*np.cos(theta)
Y = r*np.sin(theta)
ax.plot(X, Y)

#%%

import matplotlib.pyplot as plt
import numpy as np

# правые части
def v_1(r, theta):
    c = 1.0/8
    return (r*r-1)*(2*r*np.cos(theta)-1) #c*r - np.power(r,3) + np.power(r,5)

def v_2(r, theta):
    return np.ones(np.shape(r))


# Данные
r_0, r_end = 0, 1.1
theta_0, theta_end = 0, 2*np.pi
r_num = 11
theta_num = 101
#THETA, R = np.meshgrid(np.linspace(theta_0,theta_end,theta_num),
#                       np.linspace(r_0,r_end,r_num))
R, THETA = np.mgrid[r_0:r_end:r_num*1j, theta_0:theta_end:theta_num*1j]
F_1 = v_1(R, THETA)
F_2 = v_2(R, THETA)

#%%
# построение figure.Figure
fig, ax = plt.subplots(figsize=(7, 7), dpi=300,
                       subplot_kw={'projection': 'polar'})

#axs[0].set_xlim([-0.01, 0.01])
# ax.grid(True)
# ax.set_title('Title')

# ax.set_rmax(4)
ax.set_rticks([0, 0.5, 1, 1.5, 2])  # Less radial ticks
# ax.set_rlabel_position(-22.5)  # Move radial labels away from plotted line
ax.grid(True)


# фазовое пространство
ax.quiver(THETA, R, F_2, F_1, color='orange', angles='xy', 
              scale=None, scale_units='width',
              headwidth=0, headlength=0, headaxislength=0)

ax.streamplot(THETA, R, F_2, F_1, density=0.2, linewidth=None, color=None, 
              cmap=None, norm=None, arrowsize=1, arrowstyle='-|>', 
              minlength=0.1, transform=None, zorder=None, 
              maxlength=4.0, integration_direction='both', 
              broken_streamlines=False)
ax.set_ylim(0,1.1)

#%%

# построение figure.Figure
fig, ax = plt.subplots(figsize=(7, 4), dpi=300)

# фазовое пространство
ax.quiver(THETA, R, F_2, F_1, color='orange', angles='xy', 
              scale=None, scale_units='width',
              headwidth=0, headlength=0, headaxislength=0)

ax.streamplot(THETA, R, F_2, F_1, density=0.2, linewidth=None, color=None, 
              cmap=None, norm=None, arrowsize=1, arrowstyle='-|>', 
              minlength=0.1, transform=None, zorder=None, 
              maxlength=4.0, integration_direction='both', 
              broken_streamlines=False)



#%%
# построение figure.Figure
fig, ax = plt.subplots(figsize=(7, 7), dpi=300)

X = R*np.cos(THETA)
Y = R*np.sin(THETA)
U = F_1*np.cos(THETA) - R*F_2*np.sin(THETA)
V = F_1*np.sin(THETA) + R*F_2*np.cos(THETA)

# фазовое пространство
ax.quiver(X, Y, U, V, color='orange', angles='xy', 
              scale=None, scale_units='width',
              headwidth=0, headlength=0, headaxislength=0)

ax.set_title("c = 1/8")

Y_s, X_s = np.mgrid[-r_end:r_end:r_num*2*1j, -r_end:r_end:r_num*2*1j]
R_s = np.sqrt(X_s**2 + Y_s**2)
THETA_s = np.arctan2(Y_s, X_s)
F_1_s = v_1(R_s, THETA_s)
F_2_s = v_2(R_s, THETA_s)
U_s = F_1_s*np.cos(THETA_s) - R_s*F_2_s*np.sin(THETA_s)
V_s = F_1_s*np.sin(THETA_s) + R_s*F_2_s*np.cos(THETA_s)

ax.streamplot(X_s, Y_s, U_s, V_s, density=0.35, linewidth=0.5, color=None, 
              cmap=None, norm=None, arrowsize=1, arrowstyle='-|>', 
              minlength=0.1, transform=None, zorder=None, 
              maxlength=4.0, integration_direction='both', 
              broken_streamlines=False)