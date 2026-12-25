import pandas as pd
import matplotlib.pyplot as plt

# Load model results
results = pd.read_csv("model_results.csv")

print("Model Results:")
print(results)

# Metrics for comparison
metrics = ["MAE", "RMSE", "R2 Score"]

# Create graphs
for metric in metrics:

    plt.figure(figsize=(9, 5)) # 9 , 5 length and width of the graph

    bars = plt.bar(
        results["Model"], #x axis pr model names
        results[metric] # y axis pr unli performances
    )

    plt.title(f"ML Model Comparison - {metric}")
    plt.xlabel("Machine Learning Models")
    plt.ylabel(metric)

    plt.xticks(rotation=20) # 20 degree roation of the x-axis labels for better readability
    plt.grid(axis="y", alpha=0.3) # 0.3 transparency of the grid lines on the y-axis

    # Display values on bars
    for bar in bars:
        value = bar.get_height() # bar rectangular size

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            value,
            f"{value:.3f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()
    plt.savefig(f"{metric.replace(' ', '_')}_comparison.png")
    plt.show()

print("\nAll comparison graphs created successfully!")