# Physical Pendulum — Rigid Body Simulation

Numerical simulation of a physical pendulum (uniform rigid rod) using Python.
Built as part of a computational modeling study project.

## Physical Model

A uniform rigid rod of mass $m$ and length $L$, hinged at its upper end,
free to oscillate in the vertical plane.

Applying Euler's theorem for angular momentum about the hinge:

$$\ddot{\theta} = -\frac{3g\sin(\theta)}{2L}$$

where $I = \frac{1}{3}mL^2$ is the moment of inertia about the hinge.

## Numerical Method

The second-order ODE is rewritten as a first-order system:

$$\dot{y}_1 = y_2$$
$$\dot{y}_2 = -\frac{3g\sin(y_1)}{2L}$$

and solved numerically using `scipy.integrate.solve_ivp` (RK45 method).

## Initial Conditions

- Initial angle: $\theta_0 = 30°$
- Initial angular velocity: $\dot{\theta}_0 = 0$ (released from rest)
- Rod length: $L = 1$ m

## Expected period

$$T = 2\pi\sqrt{\frac{2L}{3g}} \approx 1.64 \text{ s}$$

## Results

![plot](plot.png)

## How to Run

Install dependencies:
```bash
pip install numpy scipy matplotlib
```

Run the simulation:
```bash
python pendolo_fisico.py
```

Run the animation:
```bash
python animazione.py
```