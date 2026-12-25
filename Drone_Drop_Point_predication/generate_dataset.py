import csv
import math
import random

# Physics constants
gravity = 9.81
air_density = 1.225
Cd = 0.8
area = 0.1
dt = 0.01


def derivatives(state, wind_speed, box_weight):
    x, z, vx, vz = state

    # Convert wind direction into horizontal wind component
    # 0 degrees = tailwind, 180 degrees = headwind
    wind_x = wind_speed * math.cos(
        math.radians(wind_direction)
    )

    rvx = vx - wind_x
    rvz = vz
    speed = math.sqrt(rvx**2 + rvz**2)

    drag = 0.5 * air_density * Cd * area * speed

    ax = -drag * rvx / box_weight
    az = -gravity - drag * rvz / box_weight

    return [vx, vz, ax, az]


def add_scaled(state, k, scale):
    return [state[i] + scale * k[i] for i in range(4)]


def rk4_step(state, dt, wind_speed, box_weight):
    k1 = derivatives(state, wind_speed, box_weight)

    k2 = derivatives(
        add_scaled(state, k1, dt/2),
        wind_speed, box_weight
    )

    k3 = derivatives(
        add_scaled(state, k2, dt/2),
        wind_speed, box_weight
    )

    k4 = derivatives(
        add_scaled(state, k3, dt),
        wind_speed, box_weight
    )

    return [
        state[i] + (dt/6) *
        (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
        for i in range(4)
    ]


def simulate(height, velocity, wind_speed,
             wind_direction, box_weight):

    state = [0.0, height, velocity, 0.0]

    while state[1] > 0:
        state = rk4_step(state, dt, wind_speed, box_weight)

    return state[0]


# Generate dataset
with open("drone_dataset.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "height",
        "velocity",
        "wind_speed",
        "wind_direction",
        "box_weight",
        "target_x",
        "landing_distance",
        "miss_distance"
    ])

    for i in range(1000):

        height = random.uniform(10, 50)
        velocity = random.uniform(3, 15)
        wind_speed = random.uniform(0, 5)
        wind_direction = random.uniform(0, 360)
        box_weight = random.uniform(0.5, 3)
        target_x = random.uniform(5, 60)

        landing_distance = simulate(
            height,
            velocity,
            wind_speed,
            wind_direction,
            box_weight
        )

        miss_distance = abs(target_x - landing_distance)

        writer.writerow([
            round(height, 2),
            round(velocity, 2),
            round(wind_speed, 2),
            round(wind_direction, 2),
            round(box_weight, 2),
            round(target_x, 2),
            round(landing_distance, 3),
            round(miss_distance, 3)
        ])

print("Dataset generated successfully!")
print("Total rows: 1000")
print("Total columns: 8")
print("File: drone_dataset.csv")