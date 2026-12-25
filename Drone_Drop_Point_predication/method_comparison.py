import math
import matplotlib.pyplot as plt

# Physics parameters
height = 20
wind_speed = 3
gravity = 9.81
air_density = 1.225
Cd = 0.8 #drag coeffficient
area = 0.1
mass = 1.0
dt = 0.01


# State = [x, z, vx, vz]
def derivatives(state):
    x, z, vx, vz = state

    rvx = vx - wind_speed
    rvz = vz

    speed = math.sqrt(rvx**2 + rvz**2)

    drag = 0.5 * air_density * Cd * area * speed

    ax = -drag * rvx / mass
    az = -gravity - drag * rvz / mass

    return [vx, vz, ax, az]


# Euler Method
def euler_step(state, dt):
    k = derivatives(state) #x,z,vx,vz

    return [
        state[i] + dt * k[i] #i=1,2,3,4
        for i in range(4)
    ]


# Add scaled values
def add_scaled(state, k, scale):
    return [
        state[i] + scale * k[i]
        for i in range(4)
    ]


# RK4 Method
def rk4_step(state, dt):
    k1 = derivatives(state)
    k2 = derivatives(add_scaled(state, k1, dt/2))
    k3 = derivatives(add_scaled(state, k2, dt/2))
    k4 = derivatives(add_scaled(state, k3, dt))

    return [
        state[i] + (dt/6) *
        (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
        for i in range(4)
    ]


# Simulation function
def simulate(method):

    state = [0.0, height, 8.0, 0.0]

    x_values = []
    z_values = []

    while state[1] > 0:

        x_values.append(state[0])
        z_values.append(state[1])

        state = method(state, dt)

    return state[0], x_values, z_values


# Run both methods
euler_distance, ex, ez = simulate(euler_step)
rk4_distance, rx, rz = simulate(rk4_step)


# Print comparison
print("Euler vs RK4 Comparison")
print("-----------------------")

print("Euler Landing Distance:",
      round(euler_distance, 3), "metres")

print("RK4 Landing Distance:",
      round(rk4_distance, 3), "metres")

print("Difference:",
      round(abs(euler_distance-rk4_distance), 4),
      "metres")


# Plot comparison
plt.plot(ex, ez, label="Euler Method")
plt.plot(rx, rz, label="RK4 Method")

plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Euler vs RK4 Trajectory Comparison")

plt.legend()
plt.grid()
plt.show()