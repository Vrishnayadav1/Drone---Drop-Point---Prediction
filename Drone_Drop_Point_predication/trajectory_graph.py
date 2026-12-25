import math
import matplotlib.pyplot as plt

height = 20
velocity = 8
gravity = 9.81

flight_time = math.sqrt((2 * height) / gravity)

time_values = []
distance_values = []
height_values = []

for i in range(101):
    t = flight_time * i / 100

    x = velocity * t
    z = height - 0.5 * gravity * t**2

    time_values.append(t)
    distance_values.append(x)
    height_values.append(z)
    

plt.plot(distance_values, height_values)

plt.xlabel("Horizontal Distance (metres)")
plt.ylabel("Package Height (metres)")
plt.title("Drone Package Flight Trajectory")

plt.grid()
plt.show()