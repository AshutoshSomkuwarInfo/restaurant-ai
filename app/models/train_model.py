import pandas as pd
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from transformers import Trainer, TrainingArguments
from app.data.preprocess_data import load_and_prepare_data

# Load your dataset
df = load_and_prepare_data("../../reviews.csv")

# Convert to HuggingFace dataset
dataset = Dataset.from_pandas(df[['Review', 'label']])

# Load tokenizer
model_name = "roberta-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)

def tokenize(example):
    return tokenizer(example["Review"], truncation=True, padding="max_length")

dataset = dataset.map(tokenize)

# Load model
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=3
)

# Training config
training_args = TrainingArguments(
    output_dir="./sentiment_model",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    num_train_epochs=2,
    logging_dir="./logs"
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset
)

# Train
trainer.train()

# Save model
model.save_pretrained("./sentiment_model")
tokenizer.save_pretrained("./sentiment_model")

print("✅ Model training complete!")