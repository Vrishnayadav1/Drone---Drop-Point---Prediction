import math
import matplotlib.pyplot as plt

# Initial conditions
height = 20
drone_velocity = 8
wind_speed = 3

# Physics parameters
gravity = 9.81
air_density = 1.225
drag_coefficient = 0.8
area = 0.1
mass = 1.0

dt = 0.01

# Initial position and velocity
x = 0
z = height
vx = drone_velocity
vz = 0

# Store trajectory
x_values = []
z_values = []

# Simulation
while z > 0:

    relative_vx = vx - wind_speed
    relative_vz = vz

    relative_speed = math.sqrt(
        relative_vx**2 + relative_vz**2
    )

    drag_factor = (
        0.5 * air_density *  # drag force = drag factor
        drag_coefficient * area *
        relative_speed
    )

    ax = -drag_factor * relative_vx / mass
    az = -gravity - drag_factor * relative_vz / mass

    # Update velocity
    vx = vx + ax * dt   #drone relative velocity in x direction
    vz = vz + az * dt   #drone relative velocity in z direction

    # Update position
    x = x + vx * dt  
    z = z + vz * dt

    x_values.append(x)
    z_values.append(max(z, 0))

# Results
print("Air Resistance Simulation")
print("-------------------------")
print("Landing Distance:", round(x, 2), "metres")

# Plot
plt.plot(x_values, z_values)
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Package Trajectory with Air Resistance")
plt.grid()
plt.show()