import pandas as pd
from datasets import load_dataset
from sklearn.model_selection import train_test_split
from pathlib import Path

RAW_DATASET_ID = "PolyAI/banking77"


def extract_data(
    dataset_id: str = RAW_DATASET_ID,
) -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    ds = load_dataset(dataset_id)
    label_names = ds["train"].features["label"].names
    train_df = ds["train"].to_pandas()
    test_df = ds["test"].to_pandas()
    return train_df, test_df, label_names


def transform_data(
    train_df: pd.DataFrame,
    test_df: pd.DataFrame,
    label_names: list[str],
    val_size: float = 0.15,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    def clean(df: pd.DataFrame) -> pd.DataFrame:
        out = df.dropna(subset=["text", "label"]).copy()
        out["text"] = out["text"].astype(str).str.strip()
        out = out[out["text"].str.len() > 0]
        out["label_name"] = out["label"].map(lambda i: label_names[i])
        return out.reset_index(drop=True)

    clean_train = clean(train_df)
    clean_test = clean(test_df)

    train_split, val_split = train_test_split(
        clean_train,
        test_size=val_size,
        random_state=random_state,
        stratify=clean_train["label"],
    )
    return (
        train_split.reset_index(drop=True),
        val_split.reset_index(drop=True),
        clean_test,
    )


PROCESSED_DIR = Path("data/processed")


def load_data(
    train_df: pd.DataFrame,
    val_df: pd.DataFrame,
    test_df: pd.DataFrame,
    output_dir: Path = PROCESSED_DIR,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    train_df.to_parquet(output_dir / "train.parquet", index=False)
    val_df.to_parquet(output_dir / "val.parquet", index=False)
    test_df.to_parquet(output_dir / "test.parquet", index=False)


if __name__ == "__main__":
    raw_train, raw_test, label_names = extract_data()
    train_df, val_df, test_df = transform_data(raw_train, raw_test, label_names)
    load_data(train_df, val_df, test_df)
    print(
        f"Saved train ({len(train_df)}), val ({len(val_df)}), test ({len(test_df)}) to {PROCESSED_DIR}"
    )
