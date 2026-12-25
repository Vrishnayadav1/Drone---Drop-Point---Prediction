import math

print("Drone Package Drop Point Prediction")
print("-----------------------------------")

height = float(input("Enter drone height (metres): "))
velocity = float(input("Enter drone velocity (m/s): "))

gravity = 9.81

if height <= 0 or velocity < 0:
    print("Invalid input!")

else:
    flight_time = math.sqrt((2 * height) / gravity)
    distance = velocity * flight_time

    print("\nFinal Prediction")
    print("Flight Time:", round(flight_time, 2), "seconds")
    print("Horizontal Distance:", round(distance, 2), "metres")

    print("\nPackage Flight Trajectory")
    print("Time(s) | Distance(m) | Height(m)")

    steps = 10

    for i in range(steps + 1):
        t = flight_time * i / steps 
        x = velocity * t
        z = height - 0.5 * gravity * t**2

        print(round(t, 2), "|", round(x, 2), "|", round(z, 2))