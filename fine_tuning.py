import csv
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader
import torch

# MODEL AND DEVICE
device = "cuda" if torch.cuda.is_available() else "cpu"
checkpoint = "sentence-transformers/stsb-xlm-r-multilingual"
model = SentenceTransformer(checkpoint)
model.to(device)

# READ CSV
train_examples = []

with open("dataset/dataset.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        tr = row["turkish"].strip()
        en = row["english"].strip()
        score = float(row["score"])
        train_examples.append(
            InputExample(texts=[tr, en], label=score)
        )

print(f"Toplam yüklenen örnek sayısı: {len(train_examples)}")

train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=8)

# LOSS
train_loss = losses.CosineSimilarityLoss(model)

# FINE TUNING
model.fit(
    train_objectives=[(train_dataloader, train_loss)],
    epochs=5,
    warmup_steps=int(len(train_dataloader) * 0.1),
    output_path="fine_tuned_model_from_csv_5.6_cos",
    show_progress_bar=True
)
