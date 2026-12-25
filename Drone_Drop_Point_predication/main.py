
# import math

# Step 1: Input values
# height = 20          # Drone ki height in metres
# velocity = 8         # Drone ki horizontal speed in m/s
# gravity = 9.81       # Gravitational acceleration in m/s^2

# Step 2: Calculate free-fall time
# time = math.sqrt((2 * height) / gravity)

# Step 3: Calculate horizontal distance
# distance = velocity * time

# Step 4: Display results
# print("Drone Package Drop Point Prediction")
# print("-----------------------------------")

# print("Drone Height:", height, "metres")
# print("Drone Velocity:", velocity, "m/s")
# print("Time to reach ground:", round(time, 2), "seconds") #round(time, 2) mein 2 ka matlab hai decimal ke baad 2 digits show karna.round function round off ke liye
# print("Horizontal Distance:", round(distance, 2), "metres")

#second code
import math

print("Drone Package Drop Point Prediction")
print("-----------------------------------")

height = float(input("Enter drone height (metres): "))
velocity = float(input("Enter drone velocity (m/s): "))

if height <= 0 or velocity < 0:
    print("Invalid input! Height must be positive and velocity cannot be negative.")

else:
    gravity = 9.81

    time = math.sqrt((2 * height) / gravity)
    distance = velocity * time

    print("\nPrediction Result")
    print("-----------------")
    print("Drone Height:", height, "metres")
    print("Drone Velocity:", velocity, "m/s")
    print("Time to reach ground:", round(time, 2), "seconds")
    print("Horizontal Distance:", round(distance, 2), "metres")
