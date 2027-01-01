import pandas as pd

file_path = "data/grouped_dataset.csv"
label_counts = {}
for chunk in pd.read_csv(file_path, chunksize=100_000):
    counts = chunk["Label"].value_counts()
    for label, count in counts.items():
        label_counts[label] = label_counts.get(label, 0) + count
result = pd.Series(label_counts).sort_values(ascending=False)
print("Grouped Attack Distribution:")
print(result)
print("Total records:", result.sum())
print("Number of classes:", len(result))