import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

g = 9.81
l = 1.00

def sistema(t, y): # impostazione del sistema iniziale
    y1 = y[0]
    y2 = y[1]
    dy1 = y2
    dy2 = - (3*g*np.sin(y1))/(2*l)

    return [dy1, dy2]


# risoluzione del sistema
sol = solve_ivp(sistema, [0, 10], [np.radians(30), 0])
# [t0, t] = [0, 10], [teta0, w0] = [30 (convertito da radiantia a graadi con np.radian(30), 0]

# visualizzazione del modello
plt.plot(sol.t, np.degrees(sol.y[0])) # imposto teta in funzione del tempo
plt.xlabel('t') # asse x = tempo
plt.ylabel('teta(t)') # asse y = teta
plt.title('andamento pendolo fisico')
plt.grid(True)
plt.show()