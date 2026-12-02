import re
import torch
import pandas as pd
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader
from transformers import AutoTokenizer
from .config import Config


# Map common string labels to int
_LABEL_MAP = {
    "ham": 0, "real": 0, "legitimate": 0, "genuine": 0, "0": 0,
    "spam": 1, "fake": 1, "phishing": 1, "fraud": 1, "1": 1,
}


def clean_email(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = re.sub(r"http\S+|www\S+", " ", text)       # remove URLs
    text = re.sub(r"<[^>]+>", " ", text)               # strip HTML tags
    text = re.sub(r"[^\w\s@.,!?'-]", " ", text)        # keep email-relevant chars
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _to_int_label(value) -> int:
    if isinstance(value, (int, float)):
        return int(value)
    return _LABEL_MAP.get(str(value).strip().lower(), -1)


class EmailDataset(torch.utils.data.Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        item = {k: torch.tensor(v[idx]) for k, v in self.encodings.items()}
        item["labels"] = torch.tensor(self.labels[idx], dtype=torch.long)
        return item


def load_and_prepare_data(config: Config, tokenizer: AutoTokenizer):
    df = pd.read_csv(config.data_path)

    # Combine subject + body if subject column is provided
    if config.subject_column and config.subject_column in df.columns:
        df[config.text_column] = (
            df[config.subject_column].fillna("").astype(str)
            + " "
            + df[config.text_column].fillna("").astype(str)
        )

    df = df.dropna(subset=[config.text_column, config.label_column])
    df[config.text_column] = df[config.text_column].apply(clean_email)
    df = df[df[config.text_column].str.len() > 10].copy()

    df["_label_int"] = df[config.label_column].apply(_to_int_label)
    df = df[df["_label_int"] >= 0]  # drop rows with unrecognised labels

    texts = df[config.text_column].tolist()
    labels = df["_label_int"].tolist()

    # Stratified split: train / val / test
    val_test_ratio = config.val_ratio + config.test_ratio
    relative_test = config.test_ratio / val_test_ratio

    train_texts, valtest_texts, train_labels, valtest_labels = train_test_split(
        texts, labels, test_size=val_test_ratio, random_state=config.seed, stratify=labels
    )
    val_texts, test_texts, val_labels, test_labels = train_test_split(
        valtest_texts, valtest_labels,
        test_size=relative_test, random_state=config.seed, stratify=valtest_labels
    )

    def tokenize(txts):
        return tokenizer(
            txts,
            max_length=config.max_length,
            padding="max_length",
            truncation=True,
        )

    train_dataset = EmailDataset(tokenize(train_texts), train_labels)
    val_dataset   = EmailDataset(tokenize(val_texts),   val_labels)
    test_dataset  = EmailDataset(tokenize(test_texts),  test_labels)

    train_loader = DataLoader(
        train_dataset, batch_size=config.batch_size, shuffle=True,
        num_workers=config.dataloader_num_workers, pin_memory=True,
    )
    val_loader = DataLoader(
        val_dataset, batch_size=config.eval_batch_size, shuffle=False,
        num_workers=config.dataloader_num_workers, pin_memory=True,
    )
    test_loader = DataLoader(
        test_dataset, batch_size=config.eval_batch_size, shuffle=False,
        num_workers=config.dataloader_num_workers, pin_memory=True,
    )

    real_count = train_labels.count(0)
    spam_count = train_labels.count(1)
    print(f"Train: {len(train_dataset):,} | Val: {len(val_dataset):,} | Test: {len(test_dataset):,}")
    print(f"Train labels — REAL/HAM: {real_count:,} | SPAM/FAKE: {spam_count:,}")

    return train_loader, val_loader, test_loader
