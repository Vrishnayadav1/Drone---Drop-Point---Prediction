import math
import matplotlib.pyplot as plt

# Physics parameters
height = 20
drone_velocity = 8
wind_speed = 3

gravity = 9.81
air_density = 1.225
drag_coefficient = 0.8
area = 0.1
mass = 1.0

dt = 0.01

# State = [x, z, vx, vz]
state = [0.0, height, drone_velocity, 0.0]


def derivatives(state):  #state like function ko milne wala input
    x, z, vx, vz = state

    relative_vx = vx - wind_speed
    relative_vz = vz

    relative_speed = math.sqrt(
        relative_vx**2 + relative_vz**2
    )

    drag_factor = (
        0.5 * air_density *
        drag_coefficient * area *
        relative_speed
    )

    ax = -drag_factor * relative_vx / mass
    az = -gravity - drag_factor * relative_vz / mass

    return [vx, vz, ax, az]


def add_scaled(state, k, scale): #state = current v , x // k= derivatives values  // scale = kitna multiple krna ha
    #RK4 calculation ke liye temporary values banata hai
    return [
        state[i] + scale * k[i]
        for i in range(4)
    ]


def rk4_step(state, dt):
    k1 = derivatives(state) #find velocity and acceelration of package

    k2 = derivatives(
        add_scaled(state, k1, dt / 2)
    )

    k3 = derivatives(
        add_scaled(state, k2, dt / 2)
    )

    k4 = derivatives(
        add_scaled(state, k3, dt)
    )

    return [
        state[i] + (dt / 6) *
        (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
        for i in range(4)
    ]


# Simulation
x_values = []
z_values = []

time = 0

while state[1] > 0 and time < 20:

    x_values.append(state[0])
    z_values.append(state[1])

    state = rk4_step(state, dt)
    time += dt

print("RK4 Simulation Results")
print("----------------------")
print("Landing Distance:", round(state[0], 2), "metres")
print("Flight Time:", round(time, 2), "seconds")

# Graph
plt.plot(x_values, z_values)
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Drone Package Trajectory - RK4")
plt.grid()
plt.show()