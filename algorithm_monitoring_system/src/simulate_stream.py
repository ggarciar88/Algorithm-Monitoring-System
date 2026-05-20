import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(0)

normal_data = np.random.normal(100, 10, 500)
drift_data = np.random.normal(125, 15, 200)

scores = np.concatenate([normal_data, drift_data])

df = pd.DataFrame({
    "prediction_score": scores
})

Path("data").mkdir(exist_ok=True)

df.to_csv("data/predictions.csv", index=False)

print("Prediction stream simulated.")