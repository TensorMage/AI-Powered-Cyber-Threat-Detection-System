import pandas as pd

input_file = "data/cleaned_dataset.csv"
output_file = "data/grouped_dataset.csv"

first_chunk = True

for chunk in pd.read_csv(input_file, chunksize=100_000):

    from src.preprocessing import map_attack_labels

    chunk = map_attack_labels(chunk)

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False

print("Label grouping completed!")