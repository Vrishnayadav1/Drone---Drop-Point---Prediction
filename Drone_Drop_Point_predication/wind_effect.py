import math

height = 20
drone_velocity = 8
wind_speed = 3
gravity = 9.81

flight_time = math.sqrt((2 * height) / gravity)

tailwind_velocity = drone_velocity + wind_speed
headwind_velocity = drone_velocity - wind_speed

tailwind_distance = tailwind_velocity * flight_time
headwind_distance = headwind_velocity * flight_time

print("Wind Effect on Package Drop")
print("----------------------------")

print("Flight Time:", round(flight_time, 2), "seconds")
print("Tailwind Distance:", round(tailwind_distance, 2), "metres")
print("Headwind Distance:", round(headwind_distance, 2), "metres")