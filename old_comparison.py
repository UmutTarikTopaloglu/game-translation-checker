from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer


# MODEL
checkpoint = "fine_tuned_model_from_csv_3.0"
model = SentenceTransformer(checkpoint)
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
def calculate_similarity(turkish_sentence, english_sentence):
    # ENCODE
    embeddings = model.encode([turkish_sentence, english_sentence])
    
    # SIMILARITY CALCULATION
    similarity = util.cos_sim(embeddings[0], embeddings[1])
    
    return similarity.item()


# RUN
if __name__ == "__main__":
    # SENTENCES
    turkish_sentence = "Nesnelerle etkileşimek için E tuşuna bas."
    english_sentence = "Press E to interact with objects."
    
    similarity_score = calculate_similarity(turkish_sentence, english_sentence)
    print(f"Türkçe: {turkish_sentence}")
    print(f"İngilizce: {english_sentence}")
    print(f"Benzerlik Skoru: {similarity_score:.4f}")
    print("-" * 50)
