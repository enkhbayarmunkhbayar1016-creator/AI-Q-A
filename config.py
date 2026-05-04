from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Config:
    # Model
    model_name: str = "distilbert-base-uncased"
    num_labels: int = 2
    max_length: int = 256  # emails are shorter than news articles

    # Training
    batch_size: int = 16
    eval_batch_size: int = 32
    learning_rate: float = 2e-5
    num_epochs: int = 3
    warmup_ratio: float = 0.1
    weight_decay: float = 0.01
    gradient_accumulation_steps: int = 1

    # Data — local CSV file with 40k emails
    data_path: str = "emails.csv"       # path to your CSV file
    text_column: str = "text"           # column with email body (or combined subject+body)
    subject_column: str = ""            # set to e.g. "subject" to prepend subject; leave "" to skip
    label_column: str = "label"         # 0 = real/ham, 1 = fake/spam  (or "ham"/"spam" strings)
    val_ratio: float = 0.1
    test_ratio: float = 0.1

    # Paths
    output_dir: Path = Path("output")
    model_save_path: Path = Path("output/best_model")
    log_dir: Path = Path("output/logs")

    # Misc
    seed: int = 42
    fp16: bool = True
    dataloader_num_workers: int = 4

    def __post_init__(self):
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.model_save_path.mkdir(parents=True, exist_ok=True)
        self.log_dir.mkdir(parents=True, exist_ok=True)
