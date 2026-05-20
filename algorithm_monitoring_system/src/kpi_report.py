import pandas as pd

df = pd.read_csv("data/predictions.csv")

report = {
    "mean_score": df["prediction_score"].mean(),
    "std_score": df["prediction_score"].std(),
    "max_score": df["prediction_score"].max(),
    "min_score": df["prediction_score"].min(),
}

print("=== KPI REPORT ===")

for k, v in report.items():
    print(f"{k}: {v:.2f}")