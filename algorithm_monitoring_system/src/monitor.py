import pandas as pd
import numpy as np
from scipy.stats import ks_2samp

df = pd.read_csv("data/predictions.csv")

reference = df.iloc[:500]["prediction_score"]
current = df.iloc[500:]["prediction_score"]

stat, pvalue = ks_2samp(reference, current)

print(f"KS Statistic: {stat:.4f}")
print(f"P-Value: {pvalue:.6f}")

if pvalue < 0.05:
    print("ALERT: Distribution drift detected!")
else:
    print("No significant drift detected.")

reference_mean = np.mean(reference)
current_mean = np.mean(current)

print(f"Reference Mean: {reference_mean:.2f}")
print(f"Current Mean: {current_mean:.2f}")