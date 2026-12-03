from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, f1_score
import time

DATA_DIR = Path("data/processed")


def load_splits(
    data_dir: Path = DATA_DIR,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    train_df = pd.read_parquet(data_dir / "train.parquet")
    val_df = pd.read_parquet(data_dir / "val.parquet")
    test_df = pd.read_parquet(data_dir / "test.parquet")
    return train_df, val_df, test_df


def build_baseline() -> Pipeline:
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=20000)),
            ("clf", LogisticRegression(max_iter=1000)),
        ]
    )


def evaluate(
    model: Pipeline, df: pd.DataFrame, split_name: str = "Val", threshold: float = 0.50
) -> None:
    start = time.perf_counter()
    probs = model.predict_proba(df["text"])
    elapsed_ms = (time.perf_counter() - start) * 1000

    preds = probs.argmax(axis=1)
    confidences = probs.max(axis=1)

    acc = accuracy_score(df["label"], preds)
    macro_f1 = f1_score(df["label"], preds, average="macro")
    local_mask = confidences >= threshold
    local_pct = local_mask.mean() * 100
    local_acc = (
        accuracy_score(df["label"][local_mask], preds[local_mask])
        if local_mask.any()
        else 0.0
    )

    print(
        f"[{split_name}] Acc: {acc:.4f} | Macro-F1: {macro_f1:.4f} | Mean Conf: {confidences.mean():.4f}"
    )
    print(
        f"[{split_name}] Latency: {elapsed_ms / len(df):.3f} ms/ticket | Local@{threshold:.2f}: {local_pct:.1f}% (Acc: {local_acc:.4f})"
    )


if __name__ == "__main__":
    train_df, val_df, test_df = load_splits()
    model = build_baseline()
    model.fit(train_df["text"], train_df["label"])
    evaluate(model, val_df, "Val")
    evaluate(model, test_df, "Test")
