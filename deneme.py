from sentence_transformers import SentenceTransformer, util, InputExample, losses
from transformers import AutoTokenizer


# Çok dilli modeli yükle
checkpoint = "sentence-transformers/stsb-xlm-r-multilingual"
model = SentenceTransformer(checkpoint)
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
def calculate_similarity(turkish_sentence, english_sentence):
    """
    Türkçe ve İngilizce cümlelerin benzerliğini hesaplar
    
    Args:
        turkish_sentence (str): Türkçe cümle
        english_sentence (str): İngilizce cümle
    
    Returns:
        float: Benzerlik skoru (0-1 arası)
    """
    # Cümleleri vektör temsillerine dönüştür
    embeddings = model.encode([turkish_sentence, english_sentence])
    
    # Benzerliği hesapla
    similarity = util.cos_sim(embeddings[0], embeddings[1])
    
    return similarity.item()


# Örnek kullanım
if __name__ == "__main__":
    # Tekil cümle çifti için
    turkish_sentence = "Koruyucu kalkan MP doluyken SBH çıktısını artırır."
    english_sentence = "The guardian shield boosts DPS output when MP is full."
    similarity_score = calculate_similarity(turkish_sentence, english_sentence)
    print(f"Türkçe: {turkish_sentence}")
    print(f"İngilizce: {english_sentence}")
    print(f"Eğitilmemiş benzerlik skoru: {similarity_score:.4f}")
    print("-" * 50)
