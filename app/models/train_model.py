"""
Fine-tune RoBERTa on reviews.csv (labels from star ratings).
Saves to <project_root>/sentiment_model for use by dashboard/sentiment.py

Run from project root:
  python -m app.models.train_model
"""
from pathlib import Path

import numpy as np
from datasets import Dataset
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
)

from app.data.preprocess_data import load_and_prepare_data

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REVIEWS_CSV = PROJECT_ROOT / "reviews.csv"
OUTPUT_DIR = PROJECT_ROOT / "sentiment_model"

MODEL_NAME = "roberta-base"
MAX_LENGTH = 512

ID2LABEL = {0: "NEGATIVE", 1: "NEUTRAL", 2: "POSITIVE"}
LABEL2ID = {v: k for k, v in ID2LABEL.items()}


def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    acc = float((preds == labels).mean())
    return {"accuracy": acc}


def main():
    df = load_and_prepare_data(str(REVIEWS_CSV))
    if len(df) < 10:
        raise SystemExit(
            f"Need at least 10 rows in {REVIEWS_CSV}; got {len(df)}."
        )

    df_ml = df[["Review", "label"]].reset_index(drop=True)
    raw = Dataset.from_pandas(df_ml)
    split = raw.train_test_split(test_size=0.2, seed=42)
    train_ds = split["train"]
    eval_ds = split["test"]

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize(batch):
        enc = tokenizer(
            batch["Review"],
            truncation=True,
            padding="max_length",
            max_length=MAX_LENGTH,
        )
        enc["labels"] = batch["label"]
        return enc

    train_ds = train_ds.map(
        tokenize,
        batched=True,
        remove_columns=train_ds.column_names,
    )
    eval_ds = eval_ds.map(
        tokenize,
        batched=True,
        remove_columns=eval_ds.column_names,
    )

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=3,
        id2label=ID2LABEL,
        label2id=LABEL2ID,
    )

    training_args = TrainingArguments(
        output_dir=str(OUTPUT_DIR),
        learning_rate=2e-5,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        num_train_epochs=3,
        eval_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        logging_dir=str(PROJECT_ROOT / "logs"),
        save_total_limit=2,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_ds,
        eval_dataset=eval_ds,
        compute_metrics=compute_metrics,
    )

    trainer.train()

    metrics = trainer.evaluate()
    print("Validation metrics:", metrics)

    model.save_pretrained(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"✅ Model saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
