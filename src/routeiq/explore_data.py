from datasets import load_dataset
import pandas
import numpy as np


ds = load_dataset("PolyAI/banking77")
train_df = ds["train"].to_pandas()
label_names = ds["train"].features["label"].names

print("Train Shape:", train_df.shape)
print("Total categories:", len(label_names))
print(train_df.head())

train_df["label_name"] = train_df["label"].map(lambda i: label_names[i])

print("\nMissing values:\n", train_df.isnull().sum())
print("\nDuplicate texts:", train_df["text"].duplicated().sum())
print("\nSample with label_name:\n", train_df[["text", "label", "label_name"]].head(3))

counts = train_df["label_name"].value_counts()
print(
    "\nClass counts -> min:",
    counts.min(),
    "median:",
    counts.median(),
    "max:",
    counts.max(),
)

word_counts = train_df["text"].str.split().str.len().to_numpy()
print(
    "Word counts -> min:",
    word_counts.min(),
    "p95:",
    int(np.percentile(word_counts, 95)),
    "max:",
    word_counts.max(),
)
