from sentence_transformers import SentenceTransformer, util
import torch
import time

# DEVICE AND MODEL
device = "cuda" if torch.cuda.is_available() else "cpu"
checkpoint = "fine_tuned_model_from_csv_5.6_cos"

print("Device:", device)
if device == "cuda":
    print("GPU:", torch.cuda.get_device_name(0))

model = SentenceTransformer(checkpoint, device=device)
model.eval()
torch.set_grad_enabled(False)

# FP16 (GPU varsa)
if device == "cuda":
    model.half()

# ISINMA (ÖNEMLİ)
def warmup():
    dummy = ["warmup sentence one", "warmup sentence two"]
    for _ in range(3):
        _ = model.encode(
            dummy,
            batch_size=32,
            convert_to_tensor=True,
            normalize_embeddings=True
        )
    if device == "cuda":
        torch.cuda.synchronize()

warmup()


# TIMED SIMILARITY (CACHE + BATCH)

def calculate_similarity(tr_sentence, en_sentence):
    # --- Encode TR once (cache logic) ---
    if device == "cuda":
        torch.cuda.synchronize()
    t0 = time.perf_counter()

    tr_emb = model.encode(
        tr_sentence,
        batch_size=32,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    if device == "cuda":
        torch.cuda.synchronize()
    t1 = time.perf_counter()

    # --- Encode EN (batch-ready) ---
    en_emb = model.encode(
        [en_sentence],
        batch_size=32,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    if device == "cuda":
        torch.cuda.synchronize()
    t2 = time.perf_counter()

    # --- Cosine similarity ---
    similarity = util.cos_sim(tr_emb, en_emb)[0][0]

    if device == "cuda":
        torch.cuda.synchronize()
    t3 = time.perf_counter()

    timings = {
        "tr_encode_ms": (t1 - t0) * 1000,
        "en_encode_ms": (t2 - t1) * 1000,
        "cos_ms": (t3 - t2) * 1000,
        "total_ms": (t3 - t0) * 1000,
    }

    return similarity.item(), timings

# RUN
if __name__ == "__main__":
    s_th = 0.85

    turkish_sentence = "Bu büyü düşmanları kısa süreliğine sersemletir."
    english_sentence = "This spell permanently increases your intelligence stat."
    score, times = calculate_similarity(turkish_sentence, english_sentence)

    print(f"TR: {turkish_sentence}")
    print(f"EN: {english_sentence}")
    print(f"Similarity: {score:.4f}")
    print("Timings (ms):")
    for k, v in times.items():
        print(f"  {k}: {v:.2f}")

    print("CORRECT" if score >= s_th else "NOT CORRECT")
