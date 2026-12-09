# Game Translation Checker

A Fine-tuned model that detects mistranslated game-related sentences in Turkish-English translations.

EN: You need to grind to gain this sword that increases MP.
TR: Bu mana arttıran kılıcı elde etmek için kasılman lazım
Similarity: 0.8610  
CORRECT

EN: You need to grind to gain this sword that increases MP.
TR: Bu mana arttıran kılıcı elde etmek için öğütmen lazım
Similarity: 0.2073
NOT CORRECT

## How it works

<!-- Kullanılan temel model, eğitim yöntemi (loss), karar eşiği. Madde madde yazılabilir. -->
1. **Base model:** sentence-transformers/stsb-xlm-r-multilingual
2. **Fine-tuning:** The model is fine-tuned on Turkish–English game sentence pairs, each labeled with a target similarity score (1.0 for correct, 0.0 for unrelated). Training uses CosineSimilarityLoss for 5 epochs with a batch size of 8.
3. **Result:** Both sentences are encoded into normalized embeddings and their cosine similarity is calculated. If the score is 0.85 or higher, the translation is marked as CORRECT; otherwise it is marked as NOT CORRECT.

## Dataset

The dataset contains 350 hand-built English–Turkish sentence pairs written in the style of game texts: item and spell descriptions, character stats and UI messages. Each pair is labeled with a target similarity score depending on how well the Turkish sentence matches the English original.

It also includes common gaming abbreviations (HP, MP, DPS, AOE, NPC, RPG, etc.) together with their Turkish equivalents, such as DPS → SBH (*Saniye Başına Hasar*), so the model learns to treat them as the same term. The full list is in `dataset/game_abbreviations.txt`.

Examples for the English sentence *"This mystic scroll increases critical rate instantly."*:

| Category | Turkish sentence | Label | Count |
|---|---|---|---|
| Correct translation | Bu mistik parşömen kritik oranını anında artırır. | 1.0 | 245 |
| Partially wrong (small meaning shift) | Bu **GİZEMLİ** parşömen kritik oranını **hemen** artırır. | 0.65 | 29 |
| Wrong key term | Bu mistik **TAŞ** kritik oranını anında artırır. | 0.2 | 48 |
| Unrelated sentence | Bu sabah köylüleri hasat hakkında konuşurken gördüm. | 0.0 | 28 |

The raw text files are in `dataset/`, and the final training file is `dataset/dataset.csv` (`english`, `turkish`, `score`).

## Results

The base model (`stsb-xlm-r-multilingual`) and the fine-tuned model were compared with the same threshold (0.85). A score of 0.85 or higher means **CORRECT**.

### New sentence pairs (not in the training data)

| English | Turkish | Base model | Fine-tuned | Expected |
|---|---|---|---|---|
| You need to grind to gain this sword that increases MP. | Bu mana arttıran kılıcı elde etmek için kasılman lazım | 0.741 ❌ | 0.861 ✅ | Correct |
| You need to grind to gain this sword that increases MP. | Bu mana arttıran kılıcı elde etmek için öğütmen lazım | 0.505 ✅ | 0.207 ✅ | Wrong |
| Press E to interact with objects. | Nesnelerle etkileşime geçmek için E tuşuna bas. | 0.766 ❌ | 0.908 ✅ | Correct |
| Talk to the NPC to start the quest. | Görevi başlatmak için OOK ile konuş. | 0.717 ❌ | 0.879 ✅ | Correct |
| This spell stuns enemies for a short time. | Bu büyü düşmanları kısa süreliğine sersemletir. | 0.881 ✅ | 0.914 ✅ | Correct |
| This spell permanently increases your intelligence stat. | Bu büyü düşmanları kısa süreliğine sersemletir. | 0.384 ✅ | 0.296 ✅ | Wrong |
| The fire sword deals extra damage to undead enemies. | Ateş kılıcı ölümsüz düşmanlara ekstra hasar verir. | 0.925 ✅ | 0.941 ✅ | Correct |
| The fire sword deals extra damage to undead enemies. | **Buz** kılıcı ölümsüz düşmanlara ekstra hasar verir. | 0.711 ✅ | 0.760 ✅ | Wrong |
| Healing potions restore 50 HP. | İyileştirme iksirleri 50 CP yeniler. | 0.802 ❌ | 0.848 ❌ | Correct |
| Healing potions restore 50 HP. | İyileştirme iksirleri 50 **MP** yeniler. | 0.745 ✅ | 0.796 ✅ | Wrong |
| Your inventory is full. | Envanterin **boş**. | 0.104 ✅ | 0.226 ✅ | Wrong |
| Save your game before the boss fight. | Bugün hava çok güzel. | 0.001 ✅ | -0.036 ✅ | Wrong |

**Accuracy on these 12 pairs:** base model 8/12, fine-tuned model **11/12**.

The base model already rejects wrong translations, but it scores many *correct* game translations below the threshold, especially ones with gaming slang (*kasılmak* for "grind") or Turkish abbreviations (*OOK* for "NPC"). After fine-tuning, correct translations score clearly higher, while wrong ones stay low.

### Full dataset (350 pairs, by category)

| Category | Label | Avg. score (base) | Avg. score (fine-tuned) | Accuracy (base) | Accuracy (fine-tuned) |
|---|---|---|---|---|---|
| Correct translation | 1.0 | 0.757 | 0.957 | 24% | 98% |
| Partially wrong | 0.65 | 0.706 | 0.696 | 86% | 97% |
| Wrong key term | 0.2 | 0.558 | 0.204 | 96% | 100% |
| Unrelated sentence | 0.0 | 0.099 | -0.018 | 100% | 100% |
| **Overall** | | | | **45%** | **98.6%** |

> Note: the full-dataset scores are measured on the training data, so they show how well the model learned the task rather than how it performs on unseen text. The table above with new sentence pairs is a better indicator of real-world performance.

### Limitations

When only a single key term changes (e.g. *Ateş* → *Buz*, *HP* → *MP*), the fine-tuned model still rejects the translation, but its scores (0.76–0.80) are close to the threshold. The *HP → CP* abbreviation case scored 0.848, just below the threshold. More training pairs with abbreviations and single-term changes would increase this margin.

## Project structure

```
game-translation-checker/
├── fine_tuning.py
├── main.py
├── op_deneme.py
├── deneme.py
├── old_comparison.py
├── deneme2.py
├── txt_to_csv_converter.py
├── txt_to_csv_converter_simple.py
├── abb_translate_format.py
├── abb_change.py
├── requirements.txt
└── dataset/
    ├── dataset.csv
    ├── game_sentences_fixed.txt
    ├── Kısmen_hatalı.txt
    ├── Kısmen_hatalı_yeni_27.txt
    ├── Tamamen_hatalı.txt
    ├── Alakasız.txt
    ├── game_abbreviations.txt
    ├── deneme.txt
    └── kısaltmalı cümleler çıktı.txt
```

### Training and inference

| File | Purpose |
|---|---|
| `fine_tuning.py` | Fine-tunes the base model on `dataset/dataset.csv` with `CosineSimilarityLoss` and saves the result to `fine_tuned_model_from_csv_5.6_cos/` |
| `main.py` | Loads the fine-tuned model, scores one English–Turkish pair, prints CORRECT / NOT CORRECT and the inference time |
| `op_deneme.py` | Optimized version of `main.py`: model warm-up, FP16 on GPU and separate timings for each step |
| `deneme.py` | Scores a pair with the untrained base model (baseline for comparison) |
| `old_comparison.py` | Scores a pair with an earlier checkpoint (`fine_tuned_model_from_csv_3.0`) |
| `deneme2.py` | Checks whether a CUDA GPU is available |

### Data preparation

| File | Purpose |
|---|---|
| `txt_to_csv_converter.py` | Converts `english : turkish` text files into a CSV with label 1.0 (correct translations) |
| `txt_to_csv_converter_simple.py` | Same conversion for the partially wrong translations, with label 0.65 |
| `abb_translate_format.py` | Selects the sentences that contain abbreviations (two consecutive capital letters) |
| `abb_change.py` | Replaces Turkish game abbreviations with their full forms using `game_abbreviations.txt` |

### Dataset files

| File | Content |
|---|---|
| `dataset/dataset.csv` | Final training file (`english`, `turkish`, `score`), 350 pairs |
| `dataset/game_sentences_fixed.txt` | Correct English–Turkish translations |
| `dataset/Kısmen_hatalı.txt`, `Kısmen_hatalı_yeni_27.txt` | Partially wrong translations (small meaning shifts) |
| `dataset/Tamamen_hatalı.txt` | Translations with a wrong key term |
| `dataset/Alakasız.txt` | Unrelated Turkish sentences |
| `dataset/game_abbreviations.txt` | Gaming abbreviations: English, Turkish and full Turkish form |
| `dataset/deneme.txt` | Sentence pairs that contain abbreviations |
| `dataset/kısaltmalı cümleler çıktı.txt` | The same pairs with the Turkish abbreviations written out in full |

## Usage

### 1. Install

```bash
git clone https://github.com/UmutTarikTopaloglu/game-translation-checker.git
cd game-translation-checker
pip install -r requirements.txt
```

A CUDA GPU is used automatically if available; otherwise the code runs on CPU.

### 2. Train the model

```bash
python fine_tuning.py
```

This downloads the base model `sentence-transformers/stsb-xlm-r-multilingual` from Hugging Face on the first run, fine-tunes it on `dataset/dataset.csv` and saves the result to `fine_tuned_model_from_csv_5.6_cos/`.

### 3. Check a translation

Open `main.py` and set the two sentences you want to compare:

```python
turkish_sentence = "Bu mana arttıran kılıcı elde etmek için kasılman lazım"
english_sentence = "You need to grind to gain this sword that increases MP."
```

Then run:

```bash
python main.py
```

Example output:

```
Türkçe: Bu mana arttıran kılıcı elde etmek için kasılman lazım
İngilizce: You need to grind to gain this sword that increases MP.
Similarity: 0.8610
Elapsed time: ... ms
CORRECT
```

The decision threshold is set by `s_th = 0.85` in `main.py`.

### Optional

```bash
python deneme.py      # score a pair with the untrained base model (baseline)
python op_deneme.py   # optimized inference with warm-up, FP16 on GPU and per-step timings
```

## Tech stack

| Technology | Used for |
|---|---|
| Python | Main language |
| PyTorch | Model backend, GPU (CUDA) and FP16 inference |
| Sentence-Transformers | Fine-tuning (`CosineSimilarityLoss`) and sentence embeddings |
| Hugging Face Transformers | XLM-RoBERTa model and tokenizer |
| pandas | Converting text data into CSV |
