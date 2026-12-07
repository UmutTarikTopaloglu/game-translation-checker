from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer
import torch
import time


# MODEL
device = "cuda" if torch.cuda.is_available() else "cpu"
checkpoint = "fine_tuned_model_from_csv_5.6_cos"
model = SentenceTransformer(checkpoint)
model.to(device)
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
def calculate_similarity(turkish_sentence, english_sentence):
    if torch.cuda.is_available():
        torch.cuda.synchronize()

    start = time.perf_counter()
    # ENCODE
    embeddings = model.encode([turkish_sentence, english_sentence], 
    batch_size=32,
    device=device,
    convert_to_tensor=True,
    normalize_embeddings=True)
    
    # SIMILARITY CALCULATION
    similarity = util.cos_sim(embeddings[0], embeddings[1])
    
    if torch.cuda.is_available():
        torch.cuda.synchronize()

    end = time.perf_counter()

    elapsed_time = end - start
    return similarity.item(), elapsed_time

s_th = 0.85

# RUN
if __name__ == "__main__":
    # SENTENCES
    turkish_sentence = "Bu mana arttıran kılıcı elde etmek için kasılman lazım"
    english_sentence = "You need to grind to gain this sword that increases MP."
    
    similarity_score, elapsed = calculate_similarity(turkish_sentence, english_sentence)
    print(f"Türkçe: {turkish_sentence}")
    print(f"İngilizce: {english_sentence}")
    print(f"Similarity: {similarity_score:.4f}")
    print(f"Elapsed time: {elapsed*1000:.2f} ms")
    if similarity_score >= s_th:
        print("CORRECT")
    else:
        print("NOT CORRECT")
    print("-" * 50)
