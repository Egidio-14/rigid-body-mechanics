import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

fig, ax = plt.subplots()
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.grid(True)

line, = ax.plot([], [], 'o-', lw=2)

l = 1.00
g = 9.81

def sistema(t, y): # impostazione del sistema iniziale
    y1 = y[0]
    y2 = y[1]
    dy1 = y2
    dy2 = - (3*g*np.sin(y1))/(2*l)

    return [dy1, dy2]

t_eval = np.linspace(0, 10, 500)
sol = solve_ivp(sistema, [0, 10], [np.radians(30), 0], t_eval=t_eval)

def update(frame):
    theta = sol.y[0][frame]
    x = l*np.sin(theta)
    y = - l*np.cos(theta)
    line.set_data([0, x], [0, y])
    return line,

ani = FuncAnimation(fig, update, frames=len(sol.t), interval=20)
plt.show()