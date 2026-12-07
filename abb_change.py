# dosya adları
input_file = "dataset/kısaltmalı cümleler çıktı.txt"              # cümlelerin olduğu dosya
abbr_file = "dataset/game_abbreviations.txt"           # kısaltmaların olduğu dosya
output_file = "dataset/cumleler_acilimli.txt"   # çıktı dosyası

abbr_dict = {}

# Kısaltmalar dosyasını oku
with open(abbr_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        
        parts = [p.strip() for p in line.split(",")]

        # format: İngilizce, Türkçe, Açılım
        if len(parts) == 3:
            eng_abbr, tr_abbr, full = parts
            abbr_dict[tr_abbr] = full   # Türkçe kısaltmayı aç
        else:
            print("Hatalı satır:", line)

# Cümlelerdeki Türkçe kısaltmaları aç
with open(input_file, "r", encoding="utf-8") as f_in, \
     open(output_file, "w", encoding="utf-8") as f_out:

    for line in f_in:
        line = line.strip()
        if not line:
            continue

        parts = line.split(",")
        if len(parts) != 3:
            continue

        eng, tr, score = parts

        for abbr, full in abbr_dict.items():
            tr = tr.replace(abbr, full)

        f_out.write(f"{eng},{tr},{score}\n")

print("İşlem tamamlandı →", output_file)