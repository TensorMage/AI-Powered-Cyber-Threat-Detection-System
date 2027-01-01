
import pandas as pd
from src.predict import predict_dataframe

df = pd.read_csv(
    "data/grouped_dataset.csv",
    nrows=1000
)
df = df.drop(columns=["Label"])
results = predict_dataframe(df)
print("Prediction Results:")
print(results[
    [
        "Predicted Attack",
        "Confidence",
        "Impact Score",
        "Severity Score",
        "Severity"
    ]
].head(10))
print("Attack Distribution:")
print(results["Predicted Attack"].value_counts())
print("Severity Distribution:")
print(results["Severity"].value_counts())
print("Prediction pipeline working successfully!")