import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load Dataset
data = pd.read_csv("drone_dataset.csv")

print("Dataset Loaded Successfully!")
print(data.head())

# 2. Select Input Features and Target
X = data[
    [
        "height",
        "velocity",
        "wind_speed",
        "wind_direction",
        "box_weight"
    ]
]

y = data["landing_distance"]

# 3. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 4. Create Machine Learning Models
models = {
    "Linear Regression": LinearRegression(),

    "Polynomial Regression Degree 2": Pipeline([
        ("poly", PolynomialFeatures(degree=2, include_bias=False)),
        ("scaler", StandardScaler()),
        ("model", LinearRegression())
    ]),

    "Polynomial Regression Degree 3": Pipeline([
        ("poly", PolynomialFeatures(degree=3, include_bias=False)),
        ("scaler", StandardScaler()),
        ("model", LinearRegression())
    ]),

    "Random Forest Regression": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

# 5. Train and Evaluate Models
results = []

best_model_name = None
best_model_mae = float("inf")
best_model = None

for name, model in models.items():

    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2
    })

    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    # Select Best Model using lowest MAE
    if mae < best_model_mae:
        best_model_mae = mae
        best_model_name = name
        best_model = model

# 6. Save Model Comparison Results
results_df = pd.DataFrame(results)

results_df.to_csv("model_results.csv", index=False)

print("\n========== MODEL COMPARISON ==========")
print(results_df)

# 7. Save Best Model
joblib.dump(best_model, "best_drone_model.pkl")

print("\n========== BEST MODEL ==========")
print("Best Model:", best_model_name)
print("Best Model MAE:", best_model_mae)
print("\nBest model saved successfully!")
print("File Name: best_drone_model.pkl")