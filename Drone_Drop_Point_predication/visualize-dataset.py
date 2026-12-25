import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("drone_dataset.csv")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", data.shape)

# 1. Height vs Landing Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["height"], data["landing_distance"])
plt.xlabel("Height (m)")
plt.ylabel("Landing Distance (m)")
plt.title("Height vs Landing Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Velocity vs Landing Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["velocity"], data["landing_distance"])
plt.xlabel("Velocity (m/s)")
plt.ylabel("Landing Distance (m)")
plt.title("Velocity vs Landing Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 3. Wind Speed vs Landing Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["wind_speed"], data["landing_distance"])
plt.xlabel("Wind Speed (m/s)")
plt.ylabel("Landing Distance (m)")
plt.title("Wind Speed vs Landing Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 4. Wind Direction vs Landing Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["wind_direction"], data["landing_distance"])
plt.xlabel("Wind Direction (degrees)")
plt.ylabel("Landing Distance (m)")
plt.title("Wind Direction vs Landing Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 5. Package Mass vs Landing Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["box_weight"], data["landing_distance"])
plt.xlabel("Package Mass (kg)")
plt.ylabel("Landing Distance (m)")
plt.title("Package Mass vs Landing Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 6. Target Position vs Miss Distance
plt.figure(figsize=(7, 5))
plt.scatter(data["target_x"], data["miss_distance"])
plt.xlabel("Target Position (m)")
plt.ylabel("Miss Distance (m)")
plt.title("Target Position vs Miss Distance")
plt.grid(True)
plt.tight_layout()
plt.show()

# 7. Miss Distance Distribution
plt.figure(figsize=(7, 5))
plt.hist(data["miss_distance"], bins=20)
plt.xlabel("Miss Distance (m)")
plt.ylabel("Number of Records")
plt.title("Miss Distance Distribution")
plt.grid(True)
plt.tight_layout()
plt.show()

print("All 7 Visualizations Completed!")