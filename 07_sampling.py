import pandas as pd

df = pd.read_excel("./Private/Dataset/dataset.xlsx")

df = df.dropna(subset=["District", "Crime_Category"])
df.dropna(inplace=True)

sample = (
    df.groupby(["District", "Crime_Category"], group_keys=False)
      .apply(lambda x: x.sample(frac=0.2, random_state=42))
      .reset_index(drop=True)
)

print("Original:", df.shape, " | Sample:", sample.shape)

print("\nProportion check:")
print(df["District"].value_counts(normalize=True).head())
print(sample["District"].value_counts(normalize=True).head())

sample.to_excel("./Private/Dataset/crime_sample_20pct_TEST.xlsx", index=False)
print("\nSaved as crime_sample_20pct_TEST.xlsx")

